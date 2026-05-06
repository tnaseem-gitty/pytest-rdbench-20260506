import pytest
import sys
import os
from _pytest.python import Module
from _pytest.pathlib import Path
import py

class MockConfig:
    def __init__(self):
        self.pluginmanager = None

class MockSession:
    def __init__(self, tmp_path):
        self.config = MockConfig()
        self.fspath = py.path.local(tmp_path)
        self.session = self

def test_windows_path_case_sensitivity(tmp_path, monkeypatch):
    # Simulate Windows environment
    monkeypatch.setattr(sys, 'platform', 'win32')
    
    # Create a test file
    test_file = tmp_path / 'test_file.py'
    test_file.write_text('def test_dummy(): assert True')
    
    # Create a Module instance
    session = MockSession(tmp_path)
    module = Module(Path(test_file), parent=session)
    
    # Rename the file to a different case
    new_file = tmp_path / 'TEST_FILE.py'
    os.rename(test_file, new_file)
    
    # Mock the import error
    def mock_pyimport(*args, **kwargs):
        raise module.fspath.ImportMismatchError(module.fspath, new_file)
    
    monkeypatch.setattr(module.fspath, 'pyimport', mock_pyimport)
    
    # Call _importtestmodule
    with pytest.raises(Module.CollectError) as excinfo:
        module._importtestmodule()
    
    # Check if the error message contains our custom message
    assert 'Import error: The module was found, but the file path case doesn\'t match' in str(excinfo.value)
    assert 'Please ensure the file path case matches exactly' in str(excinfo.value)

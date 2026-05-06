import pytest
import logging

def test_foo(caplog):
    print("Starting test_foo")
    caplog.set_level(logging.DEBUG)
    logging.debug("This is a debug message")
    assert caplog.records[0].levelno == logging.DEBUG

def test_bar(caplog):
    print("Starting test_bar")
    print(f"Current log level: {caplog.handler.level}")
    assert caplog.handler.level == logging.NOTSET

if __name__ == "__main__":
    pytest.main([__file__, "-v"])

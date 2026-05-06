import pytest

def test_xfail_test(request):
    mark = pytest.mark.xfail(reason="xfail")
    request.node.add_marker(mark)
    assert 0

def test_dynamic_xfail(request):
    assert True  # This should pass
    mark = pytest.mark.xfail(reason="dynamic xfail")
    request.node.add_marker(mark)
    assert False  # This should be marked as xfail

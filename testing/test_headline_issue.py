import pytest

def test_headline_with_brackets(testdir):
    testdir.makepyfile("""
        import pytest
        @pytest.mark.parametrize("a", ["..["])
        def test_boo(a):
            assert 0
    """)
    result = testdir.runpytest()
    result.stdout.fnmatch_lines([
        "*test_boo[..[]*",
    ])
    assert "test_boo[.[" not in result.stdout.str()


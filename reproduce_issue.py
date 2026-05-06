import pytest
from _pytest.mark.structures import get_unpacked_marks

@pytest.mark.foo
class Foo:
    pass

@pytest.mark.bar
class Bar:
    pass

class TestDings(Foo, Bar):
    @pytest.mark.baz
    def test_dings(self):
        pass

@pytest.mark.qux
class TestMoreDings(TestDings):
    pass

print("Markers for Foo:", [m.name for m in get_unpacked_marks(Foo)])
print("Markers for Bar:", [m.name for m in get_unpacked_marks(Bar)])
print("Markers for TestDings:", [m.name for m in get_unpacked_marks(TestDings)])
print("Markers for TestMoreDings:", [m.name for m in get_unpacked_marks(TestMoreDings)])
print("Markers for test_dings:", [m.name for m in get_unpacked_marks(TestDings.test_dings)])

print("Script completed successfully, no errors.")

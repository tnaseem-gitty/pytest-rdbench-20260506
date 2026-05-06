import sys
from _pytest.capture import CaptureFixture

def test_cafd_includes_carriage_return(capfd: CaptureFixture):
    print(f"Type of capfd: {type(capfd)}")
    print(f"Type of capfd._capture: {type(capfd._capture)}")
    sys.stdout.write('Greetings from DOS\r')
    sys.stdout.flush()  # Ensure the output is flushed
    out, err = capfd.readouterr()
    print(f"Captured output (repr): {repr(out)}")
    assert out.endswith('\r')

print("Script completed successfully, no errors.")

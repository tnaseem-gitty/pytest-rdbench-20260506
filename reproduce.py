import sys
import platform

def test_compile_false():
    try:
        compile("False", "<string>", "eval")
        print("Compilation successful")
    except Exception as e:
        print(f"Exception occurred: {type(e).__name__}: {str(e)}")

print(f"Python version: {platform.python_version()}")
print(f"Python implementation: {platform.python_implementation()}")
print(f"Python build: {platform.python_build()}")

print("\nRunning test...")
test_compile_false()
print("Test completed.")

# Add a simple assertion to check if the issue is resolved
assert compile("False", "<string>", "eval") is not None, "Compilation failed"
print("Assertion passed: 'False' can be compiled")

# Note: This script doesn't reproduce the issue on this environment.
# The original issue might be specific to debug builds of Python 3.8+.

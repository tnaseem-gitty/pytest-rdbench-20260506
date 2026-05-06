from unittest.mock import patch
import numpy as np
def some_function():
    pass

@patch(target='reproduce.some_function', new=np.array([-5.5, 3.0]))
def test_func():
    pass

if __name__ == "__main__":
    test_func()

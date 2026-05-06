import pytest
from _pytest.capture import EncodedFile
import io

def test_encoded_file_write():
    # Create a buffer to write to
    buffer = io.BytesIO()
    
    # Create an EncodedFile object
    encoded_file = EncodedFile(buffer, encoding='utf-8')
    
    # Try to write a string
    encoded_file.write("Hello, world!")
    
    # Try to write bytes
    encoded_file.write(b"Hello, bytes!")
    
    # Get the contents of the buffer
    buffer_contents = buffer.getvalue()
    
    print(f"Buffer contents: {buffer_contents}")
    
    # Check if both string and bytes were written successfully
    assert b"Hello, world!" in buffer_contents
    assert b"Hello, bytes!" in buffer_contents
    
    print("Test completed successfully.")

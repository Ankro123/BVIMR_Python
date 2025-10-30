# Q8: Binary datatypes (bytes, bytearray, memoryview)
b = b'hello'                 # bytes (immutable)
ba = bytearray(b'hi')        # bytearray (mutable)
mv = memoryview(b'abc')      # memoryview
print(b, ba, mv.tobytes())
print("This program is written and executed by Ankit, ERP: 007")

import base64
raw = base64.b64encode(b"anna:secret")
print(raw)
print(base64.b64decode(raw))
print(base64.b64decode("vjnsikamlc"))
print(type(raw))
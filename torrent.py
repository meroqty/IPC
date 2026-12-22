from pathlib import Path
from hashlib import sha1

def decode(data, pos=0):
    ch = data[pos:pos + 1]
    if ch == b"i":
        end = data.index(b"e", pos)
        return int(data[pos + 1:end]), end + 1
    if ch in (b"d", b"l"):
        result = {} if ch == b"d" else []
        pos += 1
        while data[pos:pos + 1] != b"e":
            value, pos = decode(data, pos)
            if ch == b"d":
                result[value], pos = decode(data, pos)
            else:
                result.append(value)
        return result, pos + 1
    end = data.index(b":", pos)
    size = int(data[pos:end])
    start = end + 1
    return data[start:start + size], start + size

folder = Path(__file__).parent
torrent, _ = decode((folder / "example.torrent").read_bytes())
info = torrent[b"info"]
print("announce:", torrent[b"announce"].decode())
print("info:")
print("  name:", info[b"name"].decode())
print("  length:", info[b"length"])
print("  piece length:", info[b"piece length"])
content = (folder / info[b"name"].decode()).read_bytes()
size = info[b"piece length"]
pieces = info[b"pieces"]
print("pieces:", len(pieces) // 20)
for i in range(0, len(pieces), 20):
    number = i // 20
    expected = pieces[i:i + 20]
    actual = sha1(content[number * size:(number + 1) * size]).digest()
    print(number + 1, expected.hex(), "OK" if actual == expected else "ERROR")


import zlib, hashlib

repetitive = (b'ABCD' * 10000)

# Deterministic pseudo-random-looking bytes (no extra packages needed)
less_repetitive = bytes((i * 73 + (i * i) % 251) % 256 for i in range(40000))

for name, data in [('repetitive', repetitive), ('less_repetitive', less_repetitive)]:
    packed = zlib.compress(data, level=9)
    recovered = zlib.decompress(packed)
    print(name)
    print('original:', len(data), 'compressed:', len(packed))
    print('ratio:', round(len(data) / len(packed), 2))
    print('exact recovery:', recovered == data)
    print('SHA-256:', hashlib.sha256(recovered).hexdigest())

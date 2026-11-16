
import zlib

W, H = 160, 120

def frame(offset):
    pixels = bytearray([45] * (W * H))  # uniform background

    for y in range(35, 65):
        for x in range(20 + offset, 50 + offset):
            pixels[y * W + x] = 220  # moving bright rectangle

    return bytes(pixels)


frames = [
    frame(0),
    frame(40),
    frame(80),
    frame(100),
    frame(120)
]

for i, current in enumerate(frames):
    full_size = len(zlib.compress(current, 9))

    if i == 0:
        print(i, 'compressed full frame:', full_size, '(reference frame)')
    else:
        previous = frames[i - 1]

        residual = bytes(
            a ^ b for a, b in zip(current, previous)
        )

        residual_size = len(zlib.compress(residual, 9))

        print(i, 'full:', full_size, 'XOR residual:', residual_size)

        assert bytes(
            a ^ b for a, b in zip(previous, residual)
        ) == current

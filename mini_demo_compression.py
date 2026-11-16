import wave, zlib

with wave.open('midi_demo.wav', 'rb') as w:
    frames = w.readframes(w.getnframes())

packed = zlib.compress(frames, 9)

print('PCM bytes:', len(frames))
print('zlib bytes:', len(packed))
print('Lossless:', zlib.decompress(packed) == frames)
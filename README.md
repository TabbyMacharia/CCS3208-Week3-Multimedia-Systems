# CCS3208 – Week 3: Multimedia Systems Laboratory

This repository contains my practical work for the Week 3 Multimedia Systems laboratory. The exercises explore digital audio representation, MIDI synthesis, audio compression and video compression concepts using Python.

## Objectives

- Understand MIDI events and how they represent musical instructions.
- Generate a simple audio waveform and save it as a WAV file.
- Calculate PCM audio bitrate and storage requirements.
- Investigate lossless compression using Python's `zlib` library.
- Understand lossy audio compression and bitrate trade-offs.
- Explore spatial and temporal redundancy in video frames.

## Technologies and Tools

| Tool | Version / Details |
|---|---|
| Programming language | Python 3.14.7 (64-bit) |
| IDE | PyCharm |
| Operating system | Windows 11 |
| Libraries | `math`, `wave`, `struct`, `zlib`, `hashlib` |
| FFmpeg | Not available; nominal bitrate calculations used instead |

## Repository Contents

| File | Description |
|---|---|
| `midi_synthesis.py` | Generates audio from a sequence of MIDI-like note events. |
| `midi_demo.wav` | Generated audio output. |
| `pcm_lossless.py` | Compares zlib compression efficiency for repetitive and less-repetitive data. |
| `mini_demo_compression.py` | Applies lossless compression to the generated PCM audio data. |
| `video_compression.py` | Demonstrates spatial and temporal redundancy using generated video frames and XOR residuals. |

## Practical Activities

### 1. MIDI and Audio Synthesis
Created a sequence of musical note events and converted them into a WAV audio file using Python.

### 2. PCM and Lossless Compression
Calculated PCM storage requirements and investigated how data redundancy affects zlib compression efficiency. Exact recovery was verified through decompression.

### 3. Lossy Audio Compression
Compared nominal payload sizes at 64 kbps and 128 kbps with uncompressed PCM audio. The no-FFmpeg alternative was used.

### 4. Video Compression and Redundancy
Generated five grayscale frames containing a moving rectangle. Compared compressed full frames with XOR residuals to explore spatial and temporal redundancy.

## Running the Programs

1. Install Python 3.9 or later.
2. Clone this repository.
3. Open the project folder in PyCharm or a terminal.
4. Run the required Python scripts:

```bash
python midi_synthesis.py
python pcm_lossless.py
python mini_demo_compression.py
python video_compression.py
```

Run `midi_synthesis.py` before `mini_demo_compression.py`, since the latter reads `midi_demo.wav`.

## Key Learning Outcomes

- MIDI stores musical instructions, whereas PCM stores audio samples.
- Repetitive data generally achieves better lossless compression.
- Lossless compression allows exact reconstruction of the original data.
- Lossy compression reduces file sizes by discarding less perceptually important information.
- Video compression can exploit spatial and temporal redundancy.
- XOR residuals provide a simplified demonstration of frame differences.

## Author

**Tabitha Macharia**

Computer Science Student

---

*This repository documents practical learning and experimentation in Multimedia Systems.*

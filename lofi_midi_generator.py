import random
import struct

# Chord progressions for JonaBeatz and Lofi Somnia
progressions = {
    "JonaBeatz": [
        [60, 64, 67, 71],  # Cmaj7
        [57, 60, 64, 67],  # Am7
        [62, 65, 69, 72],  # Dm7
        [55, 59, 62, 65],  # G7
    ],
    "Lofi Somnia": [
        [60, 64, 67, 71],  # Cmaj7
        [53, 57, 60, 64],  # Fmaj7
        [57, 60, 64, 67],  # Am7
        [55, 59, 62, 64],  # G6
    ],
}

def variable_length(value):
    result = [value & 0x7F]
    value >>= 7
    while value:
        result.insert(0, (value & 0x7F) | 0x80)
        value >>= 7
    return bytes(result)

def create_midi(project):
    chords = progressions[project]
    events = bytearray()

    for chord in chords:
        for i, note in enumerate(chord):
            events += variable_length(0)
            events += bytes([0x90, note, 70])

        for i, note in enumerate(chord):
            events += variable_length(1920 if i == 0 else 0)
            events += bytes([0x80, note, 0])

    events += b"\x00\xff\x2f\x00"

    header = b"MThd" + struct.pack(">IHHH", 6, 0, 1, 480)
    track = b"MTrk" + struct.pack(">I", len(events)) + events

    filename = project.lower().replace(" ", "_") + "_chords.mid"

    with open(filename, "wb") as file:
        file.write(header + track)

    print(f"Created: {filename}")

if __name__ == "__main__":
    project = random.choice(list(progressions.keys()))
    create_midi(project)

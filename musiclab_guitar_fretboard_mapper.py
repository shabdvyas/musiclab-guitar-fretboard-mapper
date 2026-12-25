"""Guitar fretboard note/scale/chord mapping."""
NOTES = ["C","C#","D","D#","E","F","F#","G","G#","A","A#","B"]
TUNING = ["E","A","D","G","B","E"]  # low to high

def fret_note(string_note, fret):
    return NOTES[(NOTES.index(string_note) + fret) % 12]

def board(frets=12):
    return {s: [fret_note(s, f) for f in range(frets + 1)] for s in TUNING}

def scale_positions(root, pattern, frets=12):
    tones = {NOTES[(NOTES.index(root) + step) % 12] for step in pattern}
    hits = []
    for si, string in enumerate(TUNING):
        for fret in range(frets + 1):
            note = fret_note(string, fret)
            if note in tones:
                hits.append((6 - si, fret, note, note == root))
    return hits

if __name__ == "__main__":
    print("Fretboard (low E at bottom), frets 0-12:")
    b = board()
    for string in reversed(TUNING):
        print(f"  {string} | " + " ".join(f"{n:<3}" for n in b[string]))
    print("\nA minor pentatonic positions (R = root):")
    hits = scale_positions("A", [0, 3, 5, 7, 10])
    for string_no in range(1, 7):
        row = [f"fret {f}{'*' if root else ''}({n})"
               for s, f, n, root in hits if s == string_no]
        print(f"  string {string_no}: {', '.join(row)}")
    print(f"Total scale tones on neck: {len(hits)}")

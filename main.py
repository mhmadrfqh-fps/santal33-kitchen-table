import os

ENTRY = """Santal 33 at the Kitchen Table - beginner recipe, 100 g batch
Weigh on a 0.1 g scale into a clean glass bottle: perfumer's alcohol 79.0 g; dipropylene glycol 2.0 g; sandalwood oil 6.0 g; ambroxan (ambrox) 3.5 g; Atlas cedarwood oil 3.0 g; iris (orris) butter 1.5 g; papyrus accord 1.5 g; leather accord 1.3 g; cardamom oil 1.2 g; violet accord 1.0 g. Total: 100.0 g.
Method: 1) Stir ambroxan into the glycol plus a splash of alcohol until dissolved. 2) Add sandalwood, cedar, papyrus and leather; swirl. 3) Add iris and violet, then cardamom last. 4) Add the rest of the alcohol, cap, shake 30 seconds.
Maceration/curing: keep dark and cool 6 weeks. Shake gently daily in week 1, then weekly; the woods and leather soften as cardamom settles. Rest 48 hours, then filter into a spray bottle. Use within a year.
Safety - patch test first: dab a drop on the inner elbow and wait 24 hours. Do not wear it if redness, itching or burning appears; keep off broken skin and away from eyes and children."""

def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()

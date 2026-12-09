"""
Out-of-Office One-Liner Showdown entry.

Line: Away until Friday, planting a garden with Mom — she's the green thumb, I'm the dirt.
Rationale: Real absence (away until Friday) + vivid human scene (planting a garden with Mom) 
+ self-deprecating turn (she's the green thumb, I'm the dirt). Warm, specific, and human.
"""

import os

LINE = "Away until Friday, planting a garden with Mom — she's the green thumb, I'm the dirt."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()

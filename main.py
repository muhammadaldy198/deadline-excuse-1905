import os

# Confidence arrived punctually; the actual work took a fictional route.

TEXT = "I was done on time in a branch I invented, reviewed by a teammate I hallucinated, and merged into a repo that never existed."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
    f.write(TEXT + "\n")

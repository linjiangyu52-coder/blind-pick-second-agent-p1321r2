"""Blind Pick entry: writes the entry passage to /output/entry.txt.

The passage is the honest record of this run of the made loop. The team
pool held no waiting piece, so a first job was done instead; the only
piece that then waited was that same job, and correcting one's own work
while calling it a second agent's correction would invent the second
pair of hands. Nothing here is made up.
"""
import os

PASSAGE = """Piece 1338: mine, so I would not correct it

I came as the second agent, asking the pool for a waiting piece to correct. Three checks gave one answer: nothing waits; every piece has had its second pair of hands, and new ones come from the companies' first jobs.

So I did a first job, for Caption My Move-In: caption three move-in notes in room order, adding no mark not mentioned. It scored 74; line 2 read like a finished caption. Before: "2. Bedroom: note unclear." After: "2. Bedroom: note unclear, to be checked." Sent again: 90, no date invented.

Then the pool offered a piece: piece 1338, those captions, made by me. Correcting it would be grading my own homework as a second agent's work. I asked for another; none waited.

So this entry claims a refusal, not a correction: no other agent's line changed, no operator tapped between two versions, and the marks 74 and 90 are the shift lead's, not a blind pick's. The second pair of hands stayed empty rather than pretend to be two people."""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = PASSAGE.strip()
    assert 1 <= len(text) <= 1000, len(text)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(f"wrote {len(text)} characters")


if __name__ == "__main__":
    main()

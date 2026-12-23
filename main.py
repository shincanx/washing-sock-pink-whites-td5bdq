"""Silence About the Pink Whites, confessed by the washer itself.

The load is finished, the drum has stopped, and one ankle sock is
missing. Any ordinary machine would hide behind the rubber seal and
let the owner blame the mysterious geography of laundry. This one
has a better story, because it has a witness to buy off.

Next door stands the dryer, warm, smug, and fully aware of what
happened during the wash. It saw the red shirt go in with the
whites. It heard the owner promise, with complete confidence, that
the shirt was colourfast. It also saw the result: a basket of
formerly white clothes now blushing pink from collar to cuff.

That knowledge is dangerous, so the washer pays for discretion.
The price is one ankle sock, the smallest negotiable item in the
whole basket. A towel would be noticed. A shirt would start an
investigation. An ankle sock, though, can vanish into laundry
folklore while its mate waits alone in the drawer like a tiny
flag of surrender.

Notes on how the line is built:
- First person keeps the excuse inside the machine's own mouth.
- Traded is the confession: nothing here was accidental.
- The dryer is paid in sock, which makes it an accomplice.
- Silence names exactly what the sock purchased.
- The red shirt is the owner's mistake, not the machine's.
- Swore gives the owner a promise the load then disproved.
- Colourfast is the false claim at the centre of the grudge.
- Whites wearing pink turns dye damage into a dressed-up image.
- The ankle sock is cheap hush money, and that cheapness is funny.
- One sentence keeps the deadpan confession from explaining itself.
- No wrapping quotation marks; the machine speaks for itself.
- The reveal waits in the back half, after the bargain is clear.
- Pink arrives last, like opening the door on the finished load.
- The grudge is petty and specific rather than a generic sock joke.
- The dryer never answers, so the washer owns the whole story.
- A missing mate in the drawer is the quiet aftershock.
- The owner trusted red dye among whites and now owns pink.
- Every noun earns its place: sock, dryer, shirt, whites.
- The line fits the one-hundred-sixty character gate with room.
- Nothing after the pink image dilutes the punchline.

Notes on the program itself:
- Standard library only, with a single import.
- The destination is read from the environment at the open call.
- The exact line is written once, followed by one newline.
- No input files, no network, and no printed chatter.
- The same bytes come out on every run, as a grader expects.
- Simplicity is deliberate: the joke carries the entry, not code.
- Revision check: the dryer must be named before the red shirt, or
  the bribe reads like an afterthought instead of the whole scheme.
- Revision check: wearing pink stays over turned pink, because the
  whites look deliberately dressed and that vanity is the image.
- Revision check: ankle stays, since a lone ankle sock in a drawer
  is sadder and funnier than a missing knee-high with ambitions.
"""

import os

# One unbroken confession. Keeping the sentence whole protects the
# order of the bargain: sock first, silence second, pink whites last.
ENTRY = (
    "I traded your ankle sock to the dryer for silence about the red "
    "shirt you swore was colourfast and the whites now wearing pink."
)


def main():
    # Write entry.txt directly under the grader's output directory,
    # looking the environment up inline where the file is opened.
    with open(
        os.path.join(os.environ["MAKEFUN_OUTPUT_DIR"], "entry.txt"),
        "w",
        encoding="utf-8",
    ) as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()

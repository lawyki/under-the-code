# Figure method (Part I first; owner, 2026-11-04)

The owner's law: the card already has its "How it works" strip, so the picture and the caption must not carry text as well. "It is really easy for an AI to write text and almost, seemingly, impossible to use visual figures. Even the figures are mostly text after probably 7 passes on them." Part I is made right first; the method below then goes to Parts II to V.

## The rules

1. **The picture carries the mechanism.** If a label explains, the drawing has failed: draw the thing instead (an arrow, a colour, a position, a size, a motion, an icon).
2. **Labels are names, never sentences.** No verbs and no result lines in the SVG. A label names a thing the reader cannot recognise from its shape (a register's name, a year, a value). Aim at six labels or fewer.
3. **The caption is one sentence** of 16 words or fewer, telling the eye where to look. It never explains how; that is the strip's job.
4. **The strip holds the detail:** the steps, the numbers, the history, the caveats. At most 150 words.
5. **Colour is a word.** One colour per role, the same in every figure of the part (Part I: gold is what acts or is on, blue is data or charge, red is what blocks or fails, green is what holds or passes), so it never needs a legend.
6. **Motion is the explanation.** What changes moves; the steps under the figure let the reader stop on each moment, so no text has to narrate the sequence.
7. **Nothing is said twice.** Not by the picture and the caption, not by the caption and the strip, not by the figure and the prose beside it.

## The colour code (owner, 2026-11-29; `scripts/figs/kit/key.py`)

"Use just the same color for register everywhere, and then just explain that once ... a compressible thing where people can double check ... we keep that colors throughout the book. Even though the designs might change." And: "rather use icons than text"; "taking the space is a big part of it".

Five colours, one meaning each, in every part. A colour never means a second thing; everything else is neutral ink.

| colour | means | covers |
|---|---|---|
| blue | data | a value and where it is kept: a register, the stack, the heap, memory |
| violet | code | instructions: the program's code, libraries, a fragment |
| red | attack or failure | what an attacker put there; something breaking or refused |
| green | safe | a check that held, a defence |
| gold | now | the step happening |

- **Icons tell the kinds apart within a colour** (stack and heap are both blue; code and libraries both violet). The set is in `key.py`; a page carries it once as a hidden sprite.
- **A kind is named in words once per figure**, where it first appears; after that the icon and the colour carry it.
- **Each figure that uses the code has a fold-out key** under its caption (`key_html`): its dots show the figure's colours while shut; open, it lists each icon with its name and a few words. It lists only what that figure uses.
- **Two sizes of type, and room.** Names are quiet small capitals at 13 units; what a thing holds is larger (15) and in its colour. Do not pack rows to save height: if text cannot be cut, the figure grows.
- Where this replaces the older Part I rule (gold = acts, blue = data or charge, red = blocks, green = holds): gold now means only "now"; a kernel, a result or a region is no longer gold or red by habit. Figures move to the code chapter by chapter.

## What works (record as it is learned)

- *Steps instead of narration (2026-11-04).* Named step buttons ("0 V | 0.7 V", "press 1 | 2 | 3") replace the "first this, then that" sentences: the reader holds each moment.
- *A thick loop and a thin wire (Fig 1.3).* Line weight says "large current" and "small signal" without the words.
- *Current moving the way the symbol's arrow points (Fig 1.4).* A picture that contradicts its own symbol reads as wrong, however good the caption.
- *Counts on the axis, not on the plot (Fig 1.6).* Labels on lines and dots read as clipping.
- *Owner-praised figures (1.1, 1.2, 1.7)* are scenes: a real object or one calm mechanism, very few words.

- *Start from what the reader already knows (2026-11-12).* A vacuum tube means nothing to a newcomer; a light bulb beside it says hot, fragile and short-lived without a word (Fig 1.3). A finger on a switch is the transistor's whole idea (Fig 1.4).
- *The same picture, one thing changed, one after the other (Fig 1.4).* One lamp loop: first a finger closes the gap, then a transistor sits in the same gap and a signal does the finger's job. In time, not side by side (see What fails).
- *Follow one real thing through (Fig 1.9).* One instruction's actual bytes moving through the machine teach the four steps; four step names on a wheel do not.
- *Zoom for big numbers (Fig 1.6).* Each step shrinks the whole previous picture into one tile, with a magnifier callout saying so.
- *Cause, then effect, as separate steps (Fig 1.5).* Charge appears on the gate; electrons gather; only then does current run.

- *Let the reader's hand be the cause (2026-11-12).* Where one quantity controls the picture (a gate voltage), give it a slider and let the picture answer; a threshold found by one's own hand is remembered (Fig 1.5, `live-figures.js`). One control, the value shown in the picture where the eye is, one sweep by itself so the reader sees what the control does.
- *A loop can live in the text.* A small always-running picture on the paper, with no card or controls, carries "this repeats" better than a full figure (section 04 of Chapter 1).

- *The reader starts it (2026-11-12, owner: "a pattern, not an exception").* A figure with a cause the reader can supply rests until pressed, with the press-here mark (a ring and a small pointer) on the thing to press. One press runs it once; it then rests again. The reader's finger replaces any drawn hand (Fig 1.4).
- *Not everything is a figure.* A card is for something the reader works or steps through. A mechanism that only needs to be seen running can sit in the text as a small picture (the loop in Chapter 1, section 04).

- *A place to learn, not a thing to learn (owner, 2026-11-12: "figures, not entire games ... places to learn, not things TO learn"; "do not replace a working simple figure with a complex one").* The test is one look: a newcomer should be able to say what the picture shows before reading its caption. One idea a figure. No rows of digits, no notation to decode, no reading order to work out, and steps or a control only where the idea cannot be seen without them. "It shows its mechanism" is not enough: the Pass 28 Fig 2.1 showed its mechanism with two gauges, three thresholds, an arrow, twenty digits in two rows and two steps, and the owner, seeing it for the first time, called it way too complex. A second try, two boxes with dots and "read as 0", was still a diagram to decode ("way too much text and isn't visible what it even represents"). The third is five flickering lamps: a thing the reader knows, judged by the reader's own eye, with one digit under each. Abstract boxes, dots and readouts are not simpler than gauges; a recognisable thing is.

- *Show the actual thing (owner, 2026-11-20, on a full adder redrawn as three named boxes: "before is better: if you can show the actual map of gates; do it ... keep it as simple as possible").* Simple means fewer words, fewer controls and nothing said twice. It does not mean a box with a name in place of the mechanism. If the real gates, the real wires or the real layout can be shown, show them, and strip everything round them.

- *Understandable comes first; simple is not cryptic (owner, 2026-11-24, on Figs 3.7 to 3.11 cut to bare blocks: "not understantable by anyone now and they look toys").* A figure about something the reader has never seen must say, in plain words in the picture, what each part is, what it holds and what happens to it: "RETURN ADDRESS · back to main", "ret → runs the attacker's bytes". Cut what is said twice; never cut the words that make it followable. A normal case against the broken case tells the story.
- *Drawn for an adult.* Fine lines, square corners, type at reading size (never display size), small quiet marks, names in small capitals. Big rounded blocks, fat coloured dots and oversized letters read as toys.

## What fails

- Result lines inside the figure ("code and data: one memory, one bus"): the caption, or the picture itself, already says it.
- Legends, when one colour rule would do.
- Explanatory sub-labels under names ("off limits to the program", "page → physical").
- Labels placed on gridlines, wires or dots.
- Symbols a newcomer has not been taught, used as the picture itself (a circuit schematic, plus and minus signs with no name).
- Step names arranged in a shape (a wheel of four words): a list in disguise.
- A dark fill behind a named shape: Gate 1 judges every fill, so shapes are outlines and moving tokens are solid colour.
- Two small pictures side by side. Halving a circuit to show it twice makes every part too small to read on a phone and the stand-in marks (a stub for a finger) stop being recognisable. One picture, full size, changed in time (Fig 1.4, round four to five).
- A drawn hand: hard to draw well small, and it stands between the reader and the switch. Let the reader press.
- See-through marks crossing each other (an arrowhead at 55 % over a line at 40 %): the overlap shows as a darker patch and reads as a clipping fault. Use one opaque colour.
- A named box in place of the mechanism ("half adder", "OR" as rectangles): simpler to draw, and it teaches nothing the caption did not already say.
- Bare acronyms and unlabelled blocks ("ROP", "NX bit", a row of A's with no words): minimal, and unreadable to the person the book is for.
- A timeline as a column of big dots and words: a list, and a childish one.

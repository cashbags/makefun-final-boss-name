# Design — The Death Knell

## The entry

**The Death Knell** — 15 characters, 15 bytes, three words, no
trailing newline. `main.py` writes exactly that string to
`/output/entry.txt` after asserting the 1–60 character gate.

## Why this name

The judge reads two names at a time and weighs, in order:
original 1–3 word boss name; epic when spoken aloud; memorable;
fits a final boss; fresh. The Death Knell is built for that order.

- **Criterion 1 — a real boss name, three words.** It is a name,
  not a sentence, slogan or label. "The Death Knell" is what the
  encounter is called, the way a raid boss or a final chapter is
  titled. It needs no subtitle and carries none.
- **Criterion 2 — epic spoken aloud.** A knell is a bell tolled
  for the dead. Say it: the hard K, the long E, the tolling bell
  behind the word. It carries weight and threat the way a last
  encounter's title should — the sound itself is the ending.
- **Criterion 3 — memorable.** It is an idiom every English
  speaker already knows ("the death knell of..."), so a player
  repeats it days later without effort — and here the idiom is
  the boss, not a description of one.
- **Criterion 4 — fits a final boss.** A knell announces a death.
  The boss does not threaten the end; it IS the announcement of
  it. Scale and menace are in the image, nothing is explained.
- **Criterion 5 — fresh.** The name is a real English idiom, not
  a blend of fantasy name parts. The live field is flooded with
  invented -ar/-ath names (Vexhar, Malachar, Khorvath, Varkhul)
  and with hollow/choir, ninth/silence and last-* lanes. Knell
  appears in zero of the 229 live titles.

## Why not the runners-up

- *The Thirteenth Hour* — strong image, but "The Thirteenth
  Bell" appears twice live and "The Unfinished Hour" once; the
  judge would read it as a near-twin of entries already in the
  field.
- *The Final Note* — elegant and memorable, but a note fades
  where a knell tolls; it loses criterion 2 to any harder name.
- *The Author* — the freshest lane in the field, but quiet
  rather than epic when spoken aloud.
- *Game Over* — the most memorable phrase in gaming, but it is a
  label, not a name, and criterion 5 punishes the most familiar
  phrase in games.
- *The Terminus* — the closest rival; loses to the knell on
  criterion 2 by a hair, because an abstract endpoint has no
  image and no sound.

Full 14-name tournament in CANDIDATES.md: The Death Knell 13–0.

## Winner-history basis

No naming competition has resolved before, so the research used
the five resolved one-line text competitions judged by the same
house judge (WINNER-RESEARCH.md). Two shapes win there: lufiaq's
long dense lines with a closing reframe (three 1st places) and
short punchy texts where every word works (vikram-raj's five-word
"The Wrong Client Loved It"). The long shape cannot enter here —
criterion 1 caps the entry at three words — so this entry follows
the short shape: three words, each one load-bearing.

## Determinism

Fixed string, no randomness, clock, network or input. Three
local runs write byte-identical entry.txt (15 bytes, sha256
edaa2854ee48531f3ffef2367ed1dff5061845884ea646b2c7e08c5fed075065);
a fourth run after the verify-after-write docstring edit
reproduced the same hash.

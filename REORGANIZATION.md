# Shelf Reorganization

Goal: after consolidation, pack every filled bin toward A1 and group similar bins next to each other. The step-by-step moves are in [reorganization-plan.csv](reorganization-plan.csv).

## Shelf layout
- Bins are counted down a column, then on to the top of the next one: A1…A17, B1…, so A17 is "next to" B1.
- Columns have different heights: A–H have 17 rows, I–K have 12, L–N have 5, O–Q have 12 (223 bins in all).
- 161 bins are filled, so when the plan is done A1–K1 are full and K2–Q12 (62 bins) are empty.

## Decisions already made (don't re-ask)
- **Group by zone, then by family.** Category alone is too broad (Fasteners is 70 bins) and Family alone is too narrow (74 families, most with one bin). Each bin goes by its main contents. Mixed bins are not split in this round.
- **Zone order** was chosen to keep a logical flow while leaving as many bins in place as possible: 34 bins stay put and 127 move, each exactly once. The user approved it on 2026-12-01.
- **Bin labels are slot positions** on the shelf. A bin that moves takes the label of its new slot.
- **Whole bins move.** Nothing is merged, split or thrown out in this round.

## Final layout
| Zone | Bins | Groups inside it, in order |
|---|---|---|
| Tools | A1–B7 | Router & rotary (A1–A3) · bits & drivers (A4–A6) · taps & dies (A7–A8) · hand tools (A9–A14) · shop supplies (A15–B4) · blades & knives (B5–B7) |
| Staples & nails | B8–B14 | Staples (B8–B10) · nails (B11–B14) |
| Screws | B15–D7 | Self-drilling & sheet metal (B15–C6) · wood, deck & drywall (C7–C11) · painted (C12–C13) · machine & socket head (C14–C17) · assorted (D1–D7) |
| Bolts, nuts & washers | D8–F4 | Hex & carriage bolts (D8–E5) · washers (E6–E10) · threaded rod & studs (E11–E13) · nuts (E14–E17) · inserts, rivet nuts & rivets (F1–F4) |
| Electrical | F5–H2 | Wire & terminals (F5–F11) · conduit & fittings (F12–G3) · straps & clips (G4–G9) · connectors & glands (G10–G14) · devices (G15–H2) |
| Plumbing | H3–H8 | Hose, gas and air fittings, pipe nipples |
| Hanging & rigging | H9–I1 | Suspension & ceiling hangers (H9–H14) · rigging, hooks & pins (H15–I1) |
| Anchors | I2–I12 | Concrete anchors & screws (I2–I7) · hollow-wall anchors (I8–I12) |
| General hardware | J1–K1 | Door hardware & hinges (J1–J2) · standoffs & spacers (J3–J6) · brackets, knobs & stock (J7–J10) · grommets & caps (J11–K1) |

## How the plan works
- 127 steps in 35 **chains**. A chain starts by filling a slot that is empty now; each next step fills the slot the previous step just emptied. The slot you carry a bin to is always empty, so no cart or swapping is needed.
- **Do the steps of a chain in order.** Chains can be done in any order, and the user can stop after any step.
- Each step's `Contents` column is a snapshot from when the plan was made, to help spot the right bin.

## Recording progress (for Claude, including from the phone)
Always `git pull` first, then commit and push after each update.

| User says | Run |
|---|---|
| "done 1-12" / "finished chain 2" | `python reorganize.py 1-12` (for a chain, look up its step numbers in the plan) |
| "skip 11, didn't fit" | `python reorganize.py --skip 11 "didn't fit"`, then re-plan the rest of that chain (its later steps need the skipped bin's slot to be empty) |
| "what's next?" | read the Progress section below (or `python reorganize.py --list`) |

- `reorganize.py` applies steps in step order. It refuses a step whose To slot is not empty yet and prints a warning. It relabels the bin's rows in both spreadsheets, sets the From slot to `Empty`, renames the bin's photo and marks the step Done. It also rewrites the Progress section below. Never edit those things by hand.
- Commit message: `Reorganize steps 1-12` (or `Skip reorganization step 11`).
- If the user re-photographs a bin during the reorganization, use its current slot label (where it sits now).

## Progress
<!-- progress:start -->
_Last updated 2026-12-03 by reorganize.py. Do not edit this section by hand._

- **Steps:** 17 done, 1 skipped, 109 to go (of 127)
- **Chains finished:** 2 of 35

**Next up** (each move goes into the slot the previous one emptied):

- Chain 4:
  - Step 19: A17 → A2 (Grinding & brushes)
  - Step 20: B14 → A17 (Glue & brackets)
  - Step 21: J2 → B14 (Cap nails)
  - Step 22: E12 → J2 (Door hinges)
  - Step 23: M2 → E12 (Threaded rod & studs)
- Chain 5:
  - Step 24: F3 → B12 (Nails)
  - Step 25: K4 → F3 (Screws & couplers)
- Chain 6:
  - Step 26: F4 → B13 (Nails)
  - Step 27: Q6 → F4 (Blind rivets)
- Chain 7:
  - Step 28: C14 → C9 (Lag screws)

**Skipped:**

- Step 17: M5 → G3. Skipped: 2-1/2in conduit fittings in M5 don't fit in G3; left in M5
<!-- progress:end -->

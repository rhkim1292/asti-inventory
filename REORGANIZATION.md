# Shelf Reorganization

Goal: after consolidation, pack every filled bin toward A1 and group similar bins next to each other. The step-by-step moves are in [reorganization-plan.csv](reorganization-plan.csv).

## Shelf layout
- Bins are counted down a column, then on to the top of the next one: A1…A17, B1…, so A17 is "next to" B1.
- Columns have different heights: A–H have 17 rows, I–K have 12, L–N have 5, O–Q have 12 (223 bins in all).
- **Two bin sizes.** Large bins are about double the size of small ones: row 17 in A–H, and rows 8–12 in I, J, K, O, P and Q (38 large slots). Every other slot is small (185).
- 161 bins are filled: 132 small and 29 large.

## Decisions already made (don't re-ask)
- **Small and large are organized separately.** A small bin only moves to a small slot and a large bin only moves to a large slot (decided 2026-12-03, after large-bin contents didn't fit in small bins). Each size is packed toward A1 on its own.
  - Small order: A1–A16, B1–B16, … H1–H16, then I1–I7, J1–J7, K1–K7, L1–L5, M1–M5, N1–N5, O1–O7, P1–P7, Q1–Q7.
  - Large order: A17, B17, … H17, then I8–I12, J8–J12, K8–K12, O8–O12, P8–P12, Q8–Q12.
- **Group by zone, then by family**, in the same zone and group order for both sizes. Each bin goes by its main contents. Mixed bins are not split in this round.
- **Bin labels are slot positions** on the shelf. A bin that moves takes the label of its new slot.
- **Whole bins move.** Nothing is merged, split or thrown out in this round.
- **Re-planned 2026-12-03.** Steps 1–18 (done, plus step 17 skipped) were kept as is. The old steps 19–127 were replaced by new steps 19–146. Within each group, bins already in the group's slots stay put, so most of the finished work holds: 33 bins stay and 128 move, each once.
- M5 (2-1/2" conduit fittings) didn't fit in G3 under the old plan (step 17, skipped); it moves to F11 in the new plan. If it still doesn't fit, skip that step and re-plan its chain.

## Final layout
**Small bins** (A1–I4 filled; I5–I7, J1–Q7 empty)

| Zone | Groups, in order |
|---|---|
| Tools | Router & rotary (A1–A2) · bits & drivers (A3–A5) · taps & dies (A6–A7) · hand tools (A8–A13) · shop supplies (A14–B4) · blades & knives (B5–B7) |
| Staples & nails | Staples (B8–B9) · nails (B10–B13) |
| Screws | Self-drilling & sheet metal (B14–C5) · wood, deck & drywall (C6–C9) · painted (C10–C11) · machine & socket head (C12–C15) · assorted (C16–D6) |
| Bolts, nuts & washers | Hex & carriage bolts (D7–E3) · washers (E4–E8) · threaded rod & studs (E9–E11) · nuts (E12–E15) · inserts, rivet nuts & rivets (E16–F3) |
| Electrical | Wire & terminals (F4–F7) · conduit & fittings (F8–F15) · straps & clips (F16–G3) · connectors & glands (G4–G8) · devices (G9–G11) |
| Plumbing | G12–G15 |
| Hanging & rigging | Suspension & ceiling hangers (G16–H2) · rigging, hooks & pins (H3–H5) |
| Anchors | Concrete anchors & screws (H6–H8) · hollow-wall anchors (H9–H13) |
| General hardware | Door hardware & hinges (H14–H15) · standoffs & spacers (H16) · brackets, knobs & stock (I1–I2) · grommets & caps (I3–I4) |

**Large bins** (A17–H17, I8–K12, O8–O12, P8 filled; P9–P12, Q8–Q12 empty)

| Zone | Groups, in order |
|---|---|
| Tools | Grinding & brushes (A17) |
| Staples & nails | Staple guns & staples (B17) |
| Screws | Stainless self-drilling screws (C17) · wood & drywall screws (D17) |
| Bolts, nuts & washers | Large hex bolts, long bolts & screws (E17–F17) |
| Electrical | Wire & terminals (G17–I8) · conduit (I9) · straps & clips (I10–I11) · devices (I12–J8) |
| Plumbing | J9–J10 |
| Hanging & rigging | Suspension & ceiling hangers (J11–K8) · rigging & chain (K9) |
| Anchors | Concrete anchors & screws (K10–K12) |
| General hardware | Standoffs & spacers (O8–O10) · brackets & plates (O11–O12) · plastic caps (P8) |

## How the plan works
- New steps 19–146 are in chains 5–39. A chain starts by filling a slot that is empty now; each next step fills the slot the previous step just emptied. The slot you carry a bin to is always empty, so no cart or swapping is needed. Chains 5–31 are small bins and chains 32–39 are large bins (see the `Size` column).
- **Do the steps of a chain in order.** Chains can be done in any order, and the user can stop after any step.
- Each step's `Contents` column is a snapshot from when the plan was made, to help spot the right bin.

## Recording progress (for Claude, including from the phone)
Always `git pull` first, then commit and push after each update.

| User says | Run |
|---|---|
| "done 19-24" / "finished chain 5" | `python reorganize.py 19-24` (for a chain, look up its step numbers in the plan) |
| "skip 23, didn't fit" | `python reorganize.py --skip 23 "didn't fit"`, then re-plan the rest of that chain (its later steps need the skipped bin's slot to be empty). Keep small and large separate when re-planning. |
| "what's next?" | read the Progress section below (or `python reorganize.py --list`) |

- `reorganize.py` applies steps in step order. It refuses a step whose To slot is not empty yet and prints a warning. It relabels the bin's rows in both spreadsheets, sets the From slot to `Empty`, renames the bin's photo and marks the step Done. It also rewrites the Progress section below. Never edit those things by hand.
- Commit message: `Reorganize steps 19-24` (or `Skip reorganization step 23`).
- If the user re-photographs a bin during the reorganization, use its current slot label (where it sits now).

## Progress
<!-- progress:start -->
_Last updated 2026-12-03 by reorganize.py. Do not edit this section by hand._

- **Steps:** 22 done, 1 skipped, 123 to go (of 146)
- **Chains finished:** 3 of 39

**Next up** (each move goes into the slot the previous one emptied):

- Chain 5:
  - Step 24: N2 → H13 (Plastic wall anchors)
- Chain 6:
  - Step 25: F4 → B12 (Nails)
  - Step 26: G9 → F4 (Heat shrink tubing)
  - Step 27: E15 → G9 (Outlets & switches)
  - Step 28: N5 → E15 (Large nuts & studs)
- Chain 7:
  - Step 29: J2 → B13 (Cap nails)
- Chain 8:
  - Step 30: D9 → C9 (Deck screws)
  - Step 31: F7 → D9 (Hex bolts)
  - Step 32: L2 → F7 (Quick wire connectors)
- Chain 9:
  - Step 33: C13 → C11 (Painted screws (bagged))

**Skipped:**

- Step 17: M5 → G3. Skipped: 2-1/2in conduit fittings in M5 don't fit in G3; left in M5
<!-- progress:end -->

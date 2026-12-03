# Shelf Reorganization

Goal: after consolidation, pack every filled bin toward A1 and group similar bins next to each other. The step-by-step moves are in [reorganization-plan.csv](reorganization-plan.csv).

## Shelf layout
- Bins are counted down a column, then on to the top of the next one: A1…A17, B1…, so A17 is "next to" B1.
- Columns have different heights: A–H have 17 rows, I–K have 12, L–N have 5, O–Q have 12 (223 bins in all).
- **Two bin sizes.** Large bins are about double the size of small ones. Large: row 17 in A–H, rows 8–12 in I–K and O–Q, and all of L–N (L–N rows 1–5 sit level with rows 8–12 of the columns beside them). That's 53 large slots; the other 170 are small.
- 161 bins are filled: 118 small and 43 large.

## Decisions already made (don't re-ask)
- **Small and large are organized separately.** A small bin only moves to a small slot and a large bin only moves to a large slot (decided 2026-12-03, after large-bin contents didn't fit in small bins). Each size is packed toward A1 on its own.
  - Small order: A1–A16, B1–B16, … H1–H16, then I1–I7, J1–J7, K1–K7, O1–O7, P1–P7, Q1–Q7.
  - Large order: A17, B17, … H17, then I8–I12, J8–J12, K8–K12, L1–L5, M1–M5, N1–N5, O8–O12, P8–P12, Q8–Q12.
- **Group by zone, then by family**, in the same zone and group order for both sizes. Each bin goes by its main contents. Mixed bins are not split in this round.
- **Bin labels are slot positions** on the shelf. A bin that moves takes the label of its new slot.
- **Whole bins move.** Nothing is merged, split or thrown out in this round.
- **Re-planned twice on 2026-12-03.** First for the row-17 / rows 8–12 sizes, then again once L–N turned out to be large too. Steps 1–23 are kept as done (step 17 skipped). Steps 24–152 are the current plan. Within each group, bins already in the group's slots stay put: 33 bins stay and 128 bins move (one of them twice, via a temporary spot; see the Note column).
- M5 (2-1/2" conduit fittings) is a large bin, so it now moves to J10, a large slot. Step 17 (M5 → G3) stays skipped.

## Final layout
**Small bins** (A1–H6 filled; H7–H16, I1–I7, J1–K7 and O1–Q7 empty)

| Zone | Groups, in order |
|---|---|
| Tools | Router & rotary (A1–A2) · Bits & drivers (A3–A5) · Taps & dies (A6–A7) · Hand tools (A8–A13) · Shop supplies (A14–B4) · Blades & knives (B5–B7) |
| Staples & nails | Staples (B8–B9) · Nails (B10–B13) |
| Screws | Self-drilling & sheet metal (B14–C5) · Wood, deck & drywall (C6–C9) · Painted (C10–C11) · Machine & socket head (C12–C15) · Assorted (C16–D5) |
| Bolts, nuts & washers | Hex & carriage bolts (D6–E1) · Washers (E2–E6) · Threaded rod & studs (E7) · Nuts (E8–E10) · Inserts, rivet nuts & rivets (E11–E14) |
| Electrical | Wire & terminals (E15–F1) · Conduit & fittings (F2–F8) · Straps & clips (F9–F12) · Connectors & glands (F13–F16) · Devices (G1) |
| Plumbing | G2–G4 |
| Hanging & rigging | Suspension & ceiling hangers (G5–G6) · Rigging, hooks & pins (G7–G9) |
| Anchors | Concrete anchors & screws (G10–G12) · Hollow-wall anchors (G13–G15) |
| General hardware | Door hardware & hinges (G16–H1) · Standoffs & spacers (H2) · Brackets, knobs & stock (H3–H4) · Grommets & caps (H5–H6) |

**Large bins** (A17–H17, I8–K12, L1–N5 and O8–O12 filled; P8–Q12 empty)

| Zone | Groups, in order |
|---|---|
| Tools | Router & rotary (A17) |
| Staples & nails | Staples (B17) |
| Screws | Self-drilling & sheet metal (C17) · Wood, deck & drywall (D17) · Assorted (E17) |
| Bolts, nuts & washers | Hex & carriage bolts (F17–H17) · Threaded rod & studs (I8–I9) · Nuts (I10) |
| Electrical | Wire & terminals (I11–J9) · Conduit & fittings (J10–J11) · Straps & clips (J12–K8) · Connectors & glands (K9) · Devices (K10–L1) |
| Plumbing | L2–L4 |
| Hanging & rigging | Suspension & ceiling hangers (L5–M3) · Rigging, hooks & pins (M4) |
| Anchors | Concrete anchors & screws (M5–N2) · Hollow-wall anchors (N3–N4) |
| General hardware | Standoffs & spacers (N5–O9) · Brackets, knobs & stock (O10–O11) · Grommets & caps (O12) |

## How the plan works
- Steps 24–152 are in chains 6–36: chains 6–27 are small bins and 28–36 are large (see the `Size` column). A chain starts by filling a slot that is empty now; each next step fills the slot the previous step just emptied, so the slot you carry a bin to is always empty.
- Chain 27 is a loop, so its first step parks one bin (Colored screws) in an empty slot (H8) and its last step moves it from there to its final slot.
- **Do the steps of a chain in order.** Chains can be done in any order, and the user can stop after any step.
- Each step's `Contents` column is a snapshot from when the plan was made, to help spot the right bin.

## Recording progress (for Claude, including from the phone)
Always `git pull` first, then commit and push after each update.

| User says | Run |
|---|---|
| "done 24-30" / "finished chain 6" | `python reorganize.py 24-30` (for a chain, look up its step numbers in the plan) |
| "skip 30, didn't fit" | `python reorganize.py --skip 30 "didn't fit"`, then re-plan the rest of that chain (its later steps need the skipped bin's slot to be empty). Keep small and large separate when re-planning. |
| "what's next?" | read the Progress section below (or `python reorganize.py --list`) |

- `reorganize.py` applies steps in step order. It refuses a step whose To slot is not empty yet and prints a warning. It relabels the bin's rows in both spreadsheets, sets the From slot to `Empty`, renames the bin's photo and marks the step Done. It also rewrites the Progress section below. Never edit those things by hand.
- Commit message: `Reorganize steps 24-30` (or `Skip reorganization step 30`).
- If the user re-photographs a bin during the reorganization, use its current slot label (where it sits now).

## Progress
<!-- progress:start -->
_Last updated 2026-12-03 by reorganize.py. Do not edit this section by hand._

- **Steps:** 27 done, 1 skipped, 124 to go (of 152)
- **Chains finished:** 6 of 36

**Next up** (each move goes into the slot the previous one emptied):

- Chain 8:
  - Step 29: F15 → F8 (Conduit pipe)
  - Step 30: G12 → F15 (Flex conduit connectors)
  - Step 31: H4 → G12 (Sleeve anchors)
  - Step 32: F16 → H4 (Cut tube stock)
  - Step 33: G16 → F16 (Snap-in connectors)
  - Step 34: D7 → G16 (Door hardware)
  - Step 35: E6 → D7 (Hex bolts & nuts)
  - Step 36: C3 → E6 (Washers)
  - Step 37: J3 → C3 (Black & assorted screws)
- Chain 9:
  - Step 38: C13 → C11 (Painted screws (bagged))

**Skipped:**

- Step 17: M5 → G3. Skipped: 2-1/2in conduit fittings in M5 don't fit in G3; left in M5
<!-- progress:end -->

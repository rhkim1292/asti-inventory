# Shelf Reorganization

Goal: after consolidation, pack every filled bin toward A1 and group similar bins next to each other. The step-by-step moves are in [reorganization-plan.csv](reorganization-plan.csv).

## Shelf layout
- Bins are counted down a column, then on to the top of the next one: A1…A17, B1…, so A17 is "next to" B1.
- Columns have different heights: A–H have 17 rows, I–K have 12, L–N have 5, O–Q have 12 (223 bins in all).
- **Three bin sizes:**
  - **Small:** rows 1–12 in A–H and rows 1–6 in I–K and O–Q (132 slots).
  - **Medium** (a little bigger): rows 13–16 in A–H and row 7 in I–K and O–Q (38 slots).
  - **Large** (about double small): row 17 in A–H, rows 8–12 in I–K and O–Q, and all of L–N, since L–N rows 1–5 sit level with rows 8–12 beside them (53 slots).
- 161 bins are filled: 90 small, 28 medium and 43 large.

## Decisions already made (don't re-ask)
- **Each size is organized separately.** A bin only moves to a slot of the same size (decided 2026-12-03, after contents didn't fit in smaller bins). Each size is packed toward A1 on its own.
  - Small order: A1–A12, B1–B12, … H1–H12, then I1–I6, J1–J6, K1–K6, O1–O6, P1–P6, Q1–Q6.
  - Medium order: A13–A16, B13–B16, … H13–H16, then I7, J7, K7, O7, P7, Q7.
  - Large order: A17, B17, … H17, then I8–I12, J8–J12, K8–K12, L1–L5, M1–M5, N1–N5, O8–O12, P8–P12, Q8–Q12.
- **Group by zone, then by family**, in the same zone and group order for every size. Each bin goes by its main contents. Mixed bins are not split in this round.
- **Bin labels are slot positions** on the shelf. A bin that moves takes the label of its new slot.
- **Whole bins move.** Nothing is merged, split or thrown out in this round.
- **Re-planned three times on 2026-12-03** as the bin sizes came to light. Steps 1–28 are kept as done (step 17 skipped). Steps 29–158 are the current plan. Within each group, bins already in the group's slots stay put: 33 bins stay and 128 bins move (two of them twice, via a temporary spot; see the Note column).
- M5 (2-1/2" conduit fittings) is a large bin and moves to a large slot. Step 17 (M5 → G3) stays skipped.

## Final layout
**Small bins** (A1–H6 filled; H7–H12, I1–Q6 empty)

| Zone | Groups, in order |
|---|---|
| Tools | Router & rotary (A1–A2) · Bits & drivers (A3–A5) · Taps & dies (A6–A7) · Hand tools (A8–A12) · Shop supplies (B1–B6) · Blades & knives (B7–B9) |
| Staples & nails | Staples (B10) · Nails (B11–C1) |
| Screws | Self-drilling & sheet metal (C2–C8) · Wood, deck & drywall (C9–C11) · Painted (C12) · Machine & socket head (D1–D3) · Assorted (D4–D9) |
| Bolts, nuts & washers | Hex & carriage bolts (D10–E7) · Washers (E8–E12) · Nuts (F1–F3) · Inserts, rivet nuts & rivets (F4–F6) |
| Electrical | Wire & terminals (F7–F9) · Conduit & fittings (F10–F11) · Straps & clips (F12–G3) · Connectors & glands (G4–G6) |
| Plumbing | G7 |
| Hanging & rigging | Suspension & ceiling hangers (G8) · Rigging, hooks & pins (G9–G10) |
| Anchors | Concrete anchors & screws (G11–H1) · Hollow-wall anchors (H2–H3) |
| General hardware | Door hardware & hinges (H4–H5) · Grommets & caps (H6) |

**Medium bins** (A13–G16 filled; H13–H16 and row 7 of I–K, O–Q empty)

| Zone | Groups, in order |
|---|---|
| Tools | Hand tools (A13) · Shop supplies (A14) |
| Staples & nails | Staples (A15) · Nails (A16) |
| Screws | Self-drilling & sheet metal (B13) · Wood, deck & drywall (B14) · Painted (B15) · Machine & socket head (B16) |
| Bolts, nuts & washers | Hex & carriage bolts (C13–C14) · Threaded rod & studs (C15) · Inserts, rivet nuts & rivets (C16) |
| Electrical | Conduit & fittings (D13–E13) · Connectors & glands (E14) · Devices (E15) |
| Plumbing | E16–F13 |
| Hanging & rigging | Suspension & ceiling hangers (F14) · Rigging, hooks & pins (F15) |
| Anchors | Hollow-wall anchors (F16) |
| General hardware | Standoffs & spacers (G13) · Brackets, knobs & stock (G14–G15) · Grommets & caps (G16) |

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
- Steps 29–158 are in chains 9–38: small bins are chains 9–25, medium 26–29 and large 30–38 (see the `Size` column). A chain starts by filling a slot that is empty now; each next step fills the slot the previous step just emptied, so the slot you carry a bin to is always empty.
- Chains 25 and 29 are loops, so each parks one bin in an empty slot first (Screws & nuts in H8; Hose clamps in H13) and moves it from there to its final slot in the chain's last step.
- **Do the steps of a chain in order.** Chains can be done in any order, and the user can stop after any step.
- Each step's `Contents` column is a snapshot from when the plan was made, to help spot the right bin.

## Recording progress (for Claude, including from the phone)
Always `git pull` first, then commit and push after each update.

| User says | Run |
|---|---|
| "done 29-35" / "finished chain 9" | `python reorganize.py 29-35` (for a chain, look up its step numbers in the plan) |
| "skip 31, didn't fit" | `python reorganize.py --skip 31 "didn't fit"`, then re-plan the rest of that chain (its later steps need the skipped bin's slot to be empty). Keep each size separate when re-planning. |
| "what's next?" | read the Progress section below (or `python reorganize.py --list`) |

- `reorganize.py` applies steps in step order. It refuses a step whose To slot is not empty yet and prints a warning. It relabels the bin's rows in both spreadsheets, sets the From slot to `Empty`, renames the bin's photo and marks the step Done. It also rewrites the Progress section below. Never edit those things by hand.
- Commit message: `Reorganize steps 29-35` (or `Skip reorganization step 31`).
- If the user re-photographs a bin during the reorganization, use its current slot label (where it sits now).

## Progress
<!-- progress:start -->
_Last updated 2026-12-03 by reorganize.py. Do not edit this section by hand._

- **Steps:** 27 done, 1 skipped, 130 to go (of 158)
- **Chains finished:** 7 of 38

**Next up** (each move goes into the slot the previous one emptied):

- Chain 9:
  - Step 29: C8 → C11 (Pocket hole screws)
  - Step 30: J3 → C8 (Black & assorted screws)
- Chain 10:
  - Step 31: G2 → D8 (Assorted screws)
  - Step 32: G7 → G2 (Conduit straps & clamps)
  - Step 33: H7 → G7 (Gas & flare fittings)
- Chain 11:
  - Step 34: C12 → D10 (Toilet & plumbing bolts)
  - Step 35: C4 → C12 (Colored screws)
  - Step 36: H3 → C4 (Self-drilling screws)
  - Step 37: K5 → H3 (Drywall anchors & screws)
- Chain 12:
  - Step 38: F7 → D11 (Hex bolts)

**Skipped:**

- Step 17: M5 → G3. Skipped: 2-1/2in conduit fittings in M5 don't fit in G3; left in M5
<!-- progress:end -->

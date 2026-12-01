# Shop Inventory Consolidation

Goal: free up bins by combining bins that hold the same kind of thing, and by sending stray items to the bin where their kind lives. The step-by-step moves are in [consolidation-plan.csv](consolidation-plan.csv).

## Decisions already made (don't re-ask)
- **Merge in place first.** Use the bins where things already are. Regrouping the shelves into zones (e.g. all bolts in one row) is a possible later round, not part of this plan.
- **All bins are about the same size**, so any bin can take any other bin's contents if there's room.
- **Keep everything.** Nothing gets thrown out unless the user says they tossed something.
- **Bag moved parts** when the target bin already has loose parts, so different screws don't mix.
- How full each bin is ("To Fill (est.)" in the plan) was estimated from the bin photos on 2026-11-24. If the user says something doesn't fit, believe them over the estimate.

## How the plan works
- 77 steps in 4 groups: Tools, Screws & nails, Bolts/nuts/anchors, Electrical. Within a group, steps are sorted by the bin things come **out of**, so the user can open one bin and hand everything out from it.
- Each step lists the From bin, the To bin, the exact items, whether it empties the From bin, and what the To bin should be called afterwards ("To Becomes").
- Doing every step empties 28 more bins, taking the shop from 37 empty bins to 65.
- Steps 11, 56, 57 and 58 say **check fit**: the target may be too tight. If it is, the step gets skipped.
- B2 becomes the **misc & oddballs** bin for things that don't belong anywhere else.

## Recording progress (for Claude, including from the phone)
Always `git pull` first, then commit and push after each update.

| User says | Run |
|---|---|
| "done 1-12" / "finished steps 1 to 12" | `python consolidate.py 1-12` |
| "skip 11, didn't fit" | `python consolidate.py --skip 11 "didn't fit"` |
| "what's next?" | read the Progress section below (or `python consolidate.py --list`) |
| "put step 56 in K11 instead" | edit that row's `To` (and `To Becomes` if needed) in the plan with the csv module, then run the step when it's done |
| "I tossed the rusty nails in F2" | update the detail rows the normal way (see CLAUDE.md) |

- `consolidate.py` moves the rows in both spreadsheets, sets emptied bins to `Empty`, deletes their photos, renames target bins, marks steps Done or Skipped, and rewrites the Progress section below. Never edit those things by hand.
- Commit message: `Consolidate steps 1-12` (or `Skip consolidation step 11`).
- When the user re-photographs a bin that received items, update it the normal way (replace its rows). The photo wins over the moved rows.

## Progress
<!-- progress:start -->
_Last updated 2026-12-01 by consolidate.py. Do not edit this section by hand._

- **Steps:** 59 done, 9 skipped, 9 to go (of 77)
- **Bins emptied by consolidation:** 20 of 25 (A6, B3, B13, H10, C9, G5, I7, J6, Q5, F5, H2, H5, H6, J1, K12, O5, O6, O8, O10, O12)
- **Empty bins in the shop now:** 57 of 223

**Still to do, by group:**

- Electrical: steps 69-77

**Next up:**

- Step 69: G15 → H16: EMT compression connectors / couplings, die-cast zinc, large; Condu...
- Step 70: H14 → L4: Power cord with 3-prong plug, black; Replacement 3-prong plugs (gro...
- Step 71: K7 → M1: Black waterproof inline wire connectors (two-gland splice housings)...
- Step 72: O9 → E5: Zinc hex nuts (bagged); Hex nuts and washers, small (bagged)
- Step 73: O9 → G6: Conduit/pipe straps and clamps, galvanized; Metal protector plates ...
- Step 74: O9 → M2: Threaded rod pieces, zinc
- Step 75: P10 → Q7: Aluminum cylindrical spacers/standoffs, large (taped plastic contai...
- Step 76: Q7 → M1: Black waterproof inline wire connectors (two-gland splice housings)

**Skipped:**

- Step 2: A1 → A11. Skipped: ratchet and socket stay in A1, they differ from the flat wrenches in A11
- Step 3: A1 → B2. Skipped: stays in A1, it belongs with the driver bits
- Step 14: B4 → B2. Skipped: tossed the foam sponge
- Step 19: B5 → J3. Skipped: about 30 assorted screws (machine, wood and self-tapping, one bag of long screws) left out loose to sort individually later; not in any bin yet
- Step 22: B17 → B10. Skipped: B17 had no blue painter's tape, just a piece of tape holding two metal pieces together; row removed
- Step 26: C12 → P4. Skipped: C12 has no true carriage bolts; the rows were flat-head bolts (18) and one hanger bolt, which stay in C12
- Step 31: F1 → J3. Skipped: User left them in F1; they are normal hex screws, not self-tapping
- Step 50: H4 → N1. H4 stays as the sleeve anchor bin, so it is not emptied; Skipped: User left the frame/nail-in anchor in H4 with the sleeve anchors
- Step 68: G10 → L4. Skipped: User left the bagged cover plates and grounding screws in G10
<!-- progress:end -->

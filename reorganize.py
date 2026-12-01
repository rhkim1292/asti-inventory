"""Record shelf reorganization progress.

Usage:
    python reorganize.py 1-12,15              # steps done: relabel those bins
    python reorganize.py --skip 11 "reason"    # step skipped (nothing moves)
    python reorganize.py --list                # steps not done yet
    python reorganize.py --status              # just refresh the progress section

Each step in reorganization-plan.csv moves one whole bin from the From slot to the
To slot, which must be empty at that moment. Steps are applied in step order. For
each done step this relabels the bin's rows in inventory-detail.csv, moves its
summary Contents in inventory.csv (the From slot becomes "Empty"), renames its
photo in bin-image/, and marks the step Done. Every run rewrites the Progress
section of REORGANIZATION.md.
"""
import csv, datetime, glob, os, re, sys

ROOT = os.path.dirname(os.path.abspath(__file__))
PLAN = os.path.join(ROOT, "reorganization-plan.csv")
DETAIL = os.path.join(ROOT, "inventory-detail.csv")
SUMMARY = os.path.join(ROOT, "inventory.csv")
IMAGES = os.path.join(ROOT, "bin-image")
DOC = os.path.join(ROOT, "REORGANIZATION.md")
START, END = "<!-- progress:start -->", "<!-- progress:end -->"


def read(path):
    with open(path, encoding="utf-8", newline="") as f:
        r = csv.DictReader(f)
        return r.fieldnames, list(r)


def write(path, cols, rows):
    with open(path, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        w.writerows(rows)


def split(label):
    m = re.fullmatch(r"([A-Z]+)(\d+)", label.strip().upper())
    if not m:
        sys.exit(f"Bad bin label: {label}")
    return m.group(1), m.group(2)


def bin_key(letter, number):
    return (letter, int(number))


def parse_steps(spec):
    steps = set()
    for part in spec.split(","):
        a, _, b = part.partition("-")
        steps.update(range(int(a), int(b or a) + 1))
    return steps


def photos(label):
    return [p for p in glob.glob(os.path.join(IMAGES, f"{label}.*"))
            if os.path.splitext(os.path.basename(p))[0] == label]


def apply_done(plan, want):
    dcols, detail = read(DETAIL)
    scols, summary = read(SUMMARY)
    summ = {s["Bin Letter"] + s["Bin Number"]: s for s in summary}
    problems = []
    for p in sorted(plan, key=lambda p: int(p["Step"])):
        if int(p["Step"]) not in want:
            continue
        if p["Status"] == "Done":
            print(f'Step {p["Step"]} already done, skipping')
            continue
        fr, to = p["From"], p["To"]
        fl, fn = split(fr)
        tl, tn = split(to)
        if summ[to]["Contents"] != "Empty" or any(
                r["Bin Letter"] == tl and r["Bin Number"] == tn for r in detail):
            problems.append(f"Step {p['Step']}: {to} is not empty yet "
                            f"(holds {summ[to]['Contents']!r}); do the earlier steps of chain {p['Chain']} first")
            continue
        if summ[fr]["Contents"] == "Empty":
            problems.append(f"Step {p['Step']}: {fr} is already empty; nothing to move")
            continue
        moved = 0
        for r in detail:
            if r["Bin Letter"] == fl and r["Bin Number"] == fn:
                r["Bin Letter"], r["Bin Number"] = tl, tn
                moved += 1
        summ[to]["Contents"], summ[fr]["Contents"] = summ[fr]["Contents"], "Empty"
        for old in photos(to):  # an empty slot should have no photo; clear any stale one
            os.remove(old)
        for img in photos(fr):
            os.rename(img, os.path.join(IMAGES, to + os.path.splitext(img)[1]))
        p["Status"] = "Done"
        print(f"Step {p['Step']}: {fr} -> {to} ({summ[to]['Contents']}, {moved} detail row(s))")

    detail.sort(key=lambda r: bin_key(r["Bin Letter"], r["Bin Number"]))
    write(DETAIL, dcols, detail)
    write(SUMMARY, scols, summary)
    for msg in problems:
        print("WARNING:", msg)


def apply_skip(plan, want, reason):
    for p in plan:
        if int(p["Step"]) in want and p["Status"] != "Done":
            p["Status"] = "Skipped"
            if reason:
                p["Note"] = f'{p["Note"]}; Skipped: {reason}' if p.get("Note") else f"Skipped: {reason}"
            print(f'Step {p["Step"]} skipped. Later steps in chain {p["Chain"]} need '
                  f'{p["From"]} empty, so they may be blocked; re-plan them if so.')


def refresh_progress(plan):
    done = [p for p in plan if p["Status"] == "Done"]
    skipped = [p for p in plan if p["Status"] == "Skipped"]
    todo = [p for p in plan if p["Status"] not in ("Done", "Skipped")]
    chains = sorted({int(p["Chain"]) for p in plan})
    chains_done = [c for c in chains if all(p["Status"] == "Done" for p in plan if int(p["Chain"]) == c)]

    lines = [f"_Last updated {datetime.date.today().isoformat()} by reorganize.py. Do not edit this section by hand._", ""]
    lines.append(f"- **Steps:** {len(done)} done, {len(skipped)} skipped, {len(todo)} to go (of {len(plan)})")
    lines.append(f"- **Chains finished:** {len(chains_done)} of {len(chains)}")
    if todo:
        lines += ["", "**Next up** (each move goes into the slot the previous one emptied):", ""]
        shown, last_chain = 0, None
        for p in todo:
            if shown >= 10:
                break
            if p["Chain"] != last_chain:
                lines.append(f"- Chain {p['Chain']}:")
                last_chain = p["Chain"]
            lines.append(f"  - Step {p['Step']}: {p['From']} → {p['To']} ({p['Contents']})")
            shown += 1
    else:
        lines += ["", "**All steps are finished.**"]
    if skipped:
        lines += ["", "**Skipped:**", ""]
        for p in skipped:
            lines.append(f"- Step {p['Step']}: {p['From']} → {p['To']}. {p.get('Note', '')}")

    with open(DOC, encoding="utf-8") as f:
        doc = f.read()
    a, b = doc.index(START) + len(START), doc.index(END)
    doc = doc[:a] + "\n" + "\n".join(lines) + "\n" + doc[b:]
    with open(DOC, "w", encoding="utf-8", newline="\n") as f:
        f.write(doc)


def main():
    args = sys.argv[1:]
    if not args:
        sys.exit(__doc__)
    pcols, plan = read(PLAN)
    if "Note" not in pcols:
        pcols.append("Note")
        for p in plan:
            p["Note"] = ""
    if args[0] == "--list":
        for p in plan:
            if p["Status"] not in ("Done", "Skipped"):
                print(f'{p["Step"]:>3}  chain {p["Chain"]:>2}  {p["From"]:>4} -> {p["To"]:<4} {p["Contents"]}')
        return
    if args[0] == "--skip":
        if len(args) < 2:
            sys.exit(__doc__)
        apply_skip(plan, parse_steps(args[1]), " ".join(args[2:]))
    elif args[0] != "--status":
        apply_done(plan, parse_steps(args[0]))
    write(PLAN, pcols, plan)
    refresh_progress(plan)


if __name__ == "__main__":
    main()

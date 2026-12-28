"""Check this discussion packet, optionally against the six-case source tree."""
import argparse
import csv
import hashlib
import io
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
REGISTER = "6a0f02e14ab51b93a8faeff62fd382901a3a886a3419c82779aaad4e049c6fcb"


def check(condition, where):
    if not condition:
        raise ValueError(f"Mismatch in {where}")


def digest(data):
    return hashlib.sha256(data).hexdigest()


def records(path):
    with path.open(encoding="utf-8", newline="") as handle:
        rows = list(csv.DictReader(handle))
    check(all(None not in r and all(r.values()) for r in rows), path)
    return rows


def manifest(file):
    return dict(reversed(line.split(maxsplit=1)) for line in
                (HERE / file).read_text(encoding="utf-8").splitlines())


def local():
    for file in ["first.sha256", "phase.sha256", "supplement.sha256", "challenge.sha256"]:
        for name, value in manifest(file).items():
            path = HERE / "readings" / name if file == "first.sha256" else HERE / name
            data = path.read_bytes()
            if path.suffix == ".csv":
                data = data.replace(b"\r\n", b"\n").replace(b"\n", b"\r\n")
            check(digest(data) == value, name)
    inputs = manifest("freeze.sha256")
    check(digest((HERE / "plan.md").read_bytes()) == manifest("edition.sha256")["plan.md"], "edition plan")
    for name in ("test/prompts.md",):
        check(digest((HERE / name).read_bytes()) == inputs[name], name)
    rows = records(HERE / "audit.csv")
    check([r["id"] for r in rows] == [f"R{i:02}" for i in range(1, 25)], "scope IDs")
    counts = [(1, 0), (1, 4), (1, 3), (1, 4), (0, 3), (1, 5)]
    for i, (b, c) in enumerate(counts, 1):
        values = [r["register"] for r in rows if r["case"] == f"UAP-{i:04}"]
        check(Counter(values) == Counter("B" * b + "C" * c), f"case {i}")
    check(Counter(r["purpose"] for r in rows if r["register"] == "C") ==
          Counter(other=7, split=10, origin=2), "C scopes")
    key = dict(zip("KLMNPQST", "CBCCBACB"))
    for i, who in enumerate(["one", "two"], 1):
        grades = records(HERE / "readings" / f"{who}.csv")
        check(len(grades) == len(rows), who)
        for a, g in zip(rows, grades):
            check((a["id"], a[f"reader_{i}"]) == (g["id"], g["grade"]), g["id"])
            expected = "origin" if i == 2 and a["id"] == "R05" else a["purpose"]
            check(g["fit"] == expected, g["id"])
        cards = records(HERE / "readings" / f"cards-{who}.csv")
        check(len(cards) == len(key) and {x["id"]: x["grade"] for x in cards} == key, who)
        diff = {r["id"]: r[f"reader_{i}"] for r in rows if r["register"] != r[f"reader_{i}"]}
        check(diff == ({"R19": "A", "R22": "B"} if i == 1 else {"R19": "A"}), diff)
    check([r["id"] for r in rows if r["reader_1"] != r["reader_2"]] == ["R22"], "pair")
    print("24 rows, 5 B, 19 C (7 other, 10 split, 2 origin). Pair agrees on 23.")
    print("48 case grades, 16/16 card expectations, local digests OK.")
    return rows, inputs


def source(root, rows, inputs):
    publication = root / "07_EDITION_HISTORY/Evidence-Tiers-26-Dec.md"
    if publication.exists():
        edition = manifest("edition.sha256")
        check(set(edition) == set(inputs), "edition packet coverage")
        for name in ("test/prompts.md", "packet/scope.csv",
                     "packet/EVIDENCE.csv", "packet/LINKS.csv"):
            check(edition[name] == inputs[name], name)
        inputs = edition
        print("Publication reconstruction. Original packet digests remain in freeze.sha256.")
    reg = root / "03_CASE_RESEARCH/ATTRIBUTIONS.csv"
    check(digest(reg.read_bytes()) == REGISTER, reg)
    source_rows = records(reg)
    check(len(source_rows) == len(rows), reg)
    buf = io.StringIO()
    writer = csv.writer(buf, lineterminator="\n")
    writer.writerow(["id", "case", "scope"])
    for i, (a, r) in enumerate(zip(rows, source_rows), 1):
        check((a["case"], a["scope"], a["register"]) ==
              (r["case_id"], r["scope"], r["category"]), a["id"])
        writer.writerow([f"R{i:02}", r["case_id"], r["scope"]])
    packet = {"packet/scope.csv": buf.getvalue().encode()}
    for sub in ["packet", "test"]:
        name = "07-Evidence-Tiers.md"
        chapter = publication if publication.exists() else root / "01_HANDBOOK" / name
        packet[f"{sub}/{name}"] = chapter.read_bytes()
    cross = root / "06_CROSS_CASE_ANALYSIS"
    for name in ["EVIDENCE.csv", "LINKS.csv"]:
        packet[f"packet/{name}"] = (cross / name).read_bytes()
    for i in range(1, 7):
        folder = root / "04_CASES" / f"UAP-{i:04}"
        files = sorted(folder.glob("0[13456]*.md"))
        packet[f"packet/{i}.md"] = "\n".join(p.read_text(encoding="utf-8") for p in files).encode()
    check(set(packet) == set(inputs) - {"plan.md", "test/prompts.md"}, "packet coverage")
    for name, data in packet.items():
        check(digest(data) == inputs[name], name)
    ids = {r["evidence_id"] for r in records(cross / "EVIDENCE.csv")}
    for a in rows:
        for term in a["EV_numbers"].split():
            ends = list(map(int, term.split("-")))
            check(1 <= len(ends) <= 2 and ends[0] <= ends[-1], term)
            for n in range(ends[0], ends[-1] + 1):
                check(f"EV-{n:04}" in ids, (a["id"], n))
    print("Six-case register, reconstructed packet and evidence IDs OK.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("checkout", nargs="?", type=Path)
    checkout = parser.parse_args().checkout
    matrix, frozen = local()
    if checkout:
        source(checkout, matrix, frozen)
    else:
        print("Source checks skipped. Supply the six-case checkout to run them.")

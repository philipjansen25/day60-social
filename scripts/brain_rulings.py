"""Pull the "| Ruling" lines out of a saved Operating Brain read (read_doc's JSON, saved to a file by the tool).

Usage: python3 -I scripts/brain_rulings.py <saved read_doc json> --seen scripts/brain_seen.txt [--save-seen]
Prints each Ruling line whose hash (first 12 hex of its sha256) is not in the seen file, in document order; with
--save-seen it then writes every current hash to that file. Use --seen, not --since: on Dec 20 twelve new lines sat
below the old stop marker, so --since <prefix> (stop at the last line read) printed none of them.
Never paste ruling text into this public repo: it names people. The seen file holds hashes only.
"""
import hashlib, json, sys


def tabs(ts):
    for t in ts:
        yield t
        yield from tabs(t.get("childTabs", []))


def text_of(el):
    out = []
    for e in el:
        if "paragraph" in e:
            out.append("".join(r.get("textRun", {}).get("content", "") for r in e["paragraph"].get("elements", [])))
        elif "table" in e:
            for row in e["table"].get("tableRows", []):
                cells = [text_of(c.get("content", [])).strip().replace("\n", " ") for c in row.get("tableCells", [])]
                out.append(" | ".join(cells) + "\n")
    return "".join(out)


def main():
    d = json.load(open(sys.argv[1]))
    c = d.get("content", d)
    since = sys.argv[sys.argv.index("--since") + 1] if "--since" in sys.argv else None
    lines = []
    for t in tabs(c.get("tabs", [])):
        for ln in text_of(t.get("documentTab", {}).get("body", {}).get("content", [])).split("\n"):
            if "| Ruling" in ln:
                lines.append(ln.strip())
    print(f"{len(lines)} Ruling lines")
    if "--seen" in sys.argv:
        path = sys.argv[sys.argv.index("--seen") + 1]
        try:
            seen = set(open(path).read().split())
        except FileNotFoundError:
            seen = set()
        hs = [hashlib.sha256(ln.encode()).hexdigest()[:12] for ln in lines]
        new = [(h, ln) for h, ln in zip(hs, lines) if h not in seen]
        print(f"{len(new)} new since the seen file")
        for h, ln in new:
            print(h, ln)
        if "--save-seen" in sys.argv:
            open(path, "w").write("\n".join(sorted(set(hs))) + "\n")
        return
    for ln in lines:
        h = hashlib.sha256(ln.encode()).hexdigest()[:12]
        if since and h.startswith(since):
            print(f"-- stop: {h} (last read)")
            break
        print(h, ln)


if __name__ == "__main__":
    main()

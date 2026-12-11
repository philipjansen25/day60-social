"""Pull the "| Ruling" lines out of a saved Operating Brain read (read_doc's JSON, saved to a file by the tool).

Usage: python3 -I scripts/brain_rulings.py <saved read_doc json> [--since <sha256 prefix>]
Prints each Ruling line with the first 12 hex of its sha256, newest first, stopping at the line whose hash starts
with the given prefix (the last one read). Never paste ruling text into this public repo: it names people.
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
    for ln in lines:
        h = hashlib.sha256(ln.encode()).hexdigest()[:12]
        if since and h.startswith(since):
            print(f"-- stop: {h} (last read)")
            break
        print(h, ln)


if __name__ == "__main__":
    main()

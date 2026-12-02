#!/usr/bin/env python3
"""Verify that index.html contains every case-study block from the transcript, verbatim.

Usage (from the YCS folder):
  python3 tools/verify-content.py                  # check index.html against docs/content-transcript.md
  python3 tools/verify-content.py --self-test      # prove the checker detects missing/changed/extra/reordered text
  python3 tools/verify-content.py --pdf-text FILE  # check transcript letters against the PDF text layer
                                                   # (FILE = output of tools/extract-pdf-text.swift)
Options:
  --html PATH --transcript PATH

How it works
  * Each transcript line  - `ID` [type]{flags} text  is one block.
  * In the HTML, the element with data-c="ID" holds that block. Its text is compared after collapsing
    whitespace only. Nothing else is normalised: quotes, dashes, case and spelling must match exactly.
  * Table rows (type th/tr) are compared cell by cell, joined with " | ".
  * Elements marked data-chrome (navigation, placeholder captions, screen-reader hints) are ignored.
  * Any other visible text inside <main> that is not inside a data-c block is reported as EXTRA.
Exit code 0 = no problems.
"""
import argparse
import html
import re
import sys
from collections import OrderedDict
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BLOCK_RE = re.compile(r"^- `(?P<id>[A-Z]+-\d{3})` \[(?P<type>[a-z0-9]+)\](?P<flags>(?:\{[a-z]+\})*) (?P<text>.+)$")
WS_RE = re.compile(r"[ \t\n\r\f ]+")
VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "track", "wbr"}
BOUNDARY = {"address", "article", "aside", "blockquote", "br", "dd", "div", "dl", "dt", "figcaption", "figure",
            "footer", "h1", "h2", "h3", "h4", "h5", "h6", "header", "hr", "li", "main", "nav", "ol", "p",
            "section", "table", "tbody", "td", "tfoot", "th", "thead", "tr", "ul"}
SKIP = {"script", "style", "template", "noscript"}


def norm(s):
    return WS_RE.sub(" ", s.replace("­", "")).strip()


# ---------------------------------------------------------------- transcript
def load_transcript(path):
    blocks = OrderedDict()
    for n, line in enumerate(Path(path).read_text(encoding="utf-8").splitlines(), 1):
        m = BLOCK_RE.match(line)
        if not m:
            continue
        bid = m.group("id")
        if bid in blocks:
            sys.exit(f"transcript line {n}: duplicate id {bid}")
        blocks[bid] = {
            "type": m.group("type"),
            "flags": set(re.findall(r"\{([a-z]+)\}", m.group("flags"))),
            "text": norm(m.group("text")),
            "section": bid.split("-")[0],
        }
    if not blocks:
        sys.exit(f"no blocks found in {path}")
    return blocks


# ---------------------------------------------------------------- html
class Node:
    __slots__ = ("tag", "attrs", "children", "parent")

    def __init__(self, tag, attrs, parent):
        self.tag, self.attrs, self.children, self.parent = tag, dict(attrs), [], parent


class TreeBuilder(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.root = Node("#root", {}, None)
        self.cur = self.root

    def handle_starttag(self, tag, attrs):
        node = Node(tag, attrs, self.cur)
        self.cur.children.append(node)
        if tag not in VOID:
            self.cur = node

    def handle_startendtag(self, tag, attrs):
        self.cur.children.append(Node(tag, attrs, self.cur))

    def handle_endtag(self, tag):
        n = self.cur
        while n is not self.root and n.tag != tag:
            n = n.parent
        if n is not self.root:
            self.cur = n.parent

    def handle_data(self, data):
        self.cur.children.append(data)


def parse_html(text):
    b = TreeBuilder()
    b.feed(text)
    b.close()
    return b.root


def ignored(node):
    return node.tag in SKIP or "data-chrome" in node.attrs


def text_of(node, top=True):
    """Visible text of a block element, excluding chrome and nested blocks."""
    if node.tag in ("tr",) and top:
        cells = [c for c in node.children if isinstance(c, Node) and c.tag in ("td", "th")]
        return " | ".join(norm(text_of(c, False)) for c in cells)
    out = []
    for ch in node.children:
        if isinstance(ch, str):
            out.append(ch)
        elif ignored(ch) or "data-c" in ch.attrs:
            continue
        else:
            sep = " " if ch.tag in BOUNDARY else ""
            out.append(sep + text_of(ch, False) + sep)
    return "".join(out) if not top else norm("".join(out))


def find(node, pred):
    if isinstance(node, Node):
        if pred(node):
            yield node
        for ch in node.children:
            yield from find(ch, pred)


def stray_text(node, inside_block=False):
    """Text in <main> that is neither in a data-c block nor marked as chrome."""
    found = []
    for ch in node.children:
        if isinstance(ch, str):
            if not inside_block and norm(ch):
                found.append(norm(ch))
        elif ignored(ch):
            continue
        else:
            found += stray_text(ch, inside_block or "data-c" in ch.attrs)
    return found


def collect(html_text):
    root = parse_html(html_text)
    mains = list(find(root, lambda n: n.tag == "main"))
    scope = mains[0] if mains else root
    order, blocks, dupes = [], {}, []
    for el in find(scope, lambda n: "data-c" in n.attrs):
        bid = el.attrs["data-c"]
        if bid in blocks:
            dupes.append(bid)
        blocks[bid] = text_of(el)
        order.append(bid)
    return order, blocks, dupes, stray_text(scope), bool(mains)


# ---------------------------------------------------------------- compare
def compare(transcript, html_text):
    order, found, dupes, stray, has_main = collect(html_text)
    issues = {"missing": [], "changed": [], "unknown": [], "duplicate": dupes, "order": [], "extra": stray}
    for bid, b in transcript.items():
        if bid not in found:
            issues["missing"].append(bid)
        elif found[bid] != b["text"]:
            issues["changed"].append((bid, b["text"], found[bid]))
    index = {bid: i for i, bid in enumerate(transcript)}
    last = -1
    for bid in order:
        if bid not in index:
            issues["unknown"].append(bid)
            continue
        if index[bid] < last:
            issues["order"].append(bid)
        last = max(last, index[bid])
    if not has_main:
        issues["extra"].insert(0, "(no <main> element found; scanned whole document)")
    return issues, found


def counts_table(transcript, found):
    sections = OrderedDict()
    for bid, b in transcript.items():
        s = sections.setdefault(b["section"], OrderedDict())
        c = s.setdefault(b["type"], [0, 0])
        c[0] += 1
        if found.get(bid) == b["text"]:
            c[1] += 1
    lines = [f"{'section':<6} {'type':<8} {'source':>6} {'on page':>8}"]
    for sec, types in sections.items():
        for t, (src, ok) in types.items():
            flag = "" if src == ok else "  <-"
            lines.append(f"{sec:<6} {t:<8} {src:>6} {ok:>8}{flag}")
    return "\n".join(lines)


def report(issues, transcript, found, verbose=True):
    total = sum(len(v) for v in issues.values())
    if verbose:
        print(counts_table(transcript, found))
        print()
        for bid in issues["missing"]:
            print(f"MISSING   {bid}  [{transcript[bid]['type']}] {transcript[bid]['text'][:90]}")
        for bid, want, got in issues["changed"]:
            print(f"CHANGED   {bid}\n   source: {want}\n   page:   {got}")
        for bid in issues["unknown"]:
            print(f"UNKNOWN   data-c=\"{bid}\" is not in the transcript")
        for bid in issues["duplicate"]:
            print(f"DUPLICATE data-c=\"{bid}\" appears more than once")
        for bid in issues["order"]:
            print(f"ORDER     {bid} appears earlier on the page than in the source")
        for t in issues["extra"]:
            print(f"EXTRA     {t[:100]}")
        print()
        summary = ", ".join(f"{k} {len(v)}" for k, v in issues.items())
        print(f"{len(transcript)} source blocks · {summary}")
        print("RESULT: PASS" if total == 0 else "RESULT: FAIL")
    return total


# ---------------------------------------------------------------- self-test
def render_fixture(transcript, blocks=None):
    blocks = blocks or {bid: b["text"] for bid, b in transcript.items()}
    parts = ["<main>", '<nav data-chrome><a href="#x">Contents</a></nav>']
    for bid, text in blocks.items():
        if transcript[bid]["type"] in ("th", "tr"):
            cells = "".join(f"<td>{html.escape(c)}</td>" for c in text.split(" | "))
            parts.append(f'<table><tr data-c="{bid}">{cells}</tr></table>')
        else:
            parts.append(f'<p data-c="{bid}">{html.escape(text)}<span data-chrome>(hint)</span></p>')
    parts.append("</main>")
    return "\n".join(parts)


def self_test(transcript):
    ok = True
    issues, _ = compare(transcript, render_fixture(transcript))
    clean = sum(len(v) for v in issues.values()) == 0
    print(f"[{'ok' if clean else 'FAIL'}] faithful copy of all {len(transcript)} blocks -> 0 issues")
    ok &= clean

    ids = list(transcript)
    mutated = {bid: b["text"] for bid, b in transcript.items()}
    del mutated[ids[3]]                                    # missing
    mutated[ids[5]] = mutated[ids[5]].replace("e", "é", 1)  # changed letter
    mutated[ids[7]], mutated[ids[8]] = mutated[ids[8]], mutated[ids[7]]  # swap text (2 changed)
    fixture = render_fixture(transcript, mutated).replace("</main>", "<p>Invented sentence.</p></main>")
    a, b = ids[10], ids[11]
    fixture = fixture.replace(f'data-c="{a}"', 'data-c="TMP"').replace(f'data-c="{b}"', f'data-c="{a}"') \
                     .replace('data-c="TMP"', f'data-c="{b}"')      # reorder ids
    issues, _ = compare(transcript, fixture)
    expect = {"missing": 1, "extra": 1}
    got = {k: len(v) for k, v in issues.items()}
    checks = [
        ("missing block detected", got["missing"] == expect["missing"]),
        ("changed letter + swapped text detected", got["changed"] >= 3),
        ("invented text detected as extra", got["extra"] == expect["extra"]),
        ("reordered blocks detected", got["order"] >= 1),
    ]
    for name, passed in checks:
        print(f"[{'ok' if passed else 'FAIL'}] {name}  ({got})")
        ok &= passed
    print("SELF-TEST:", "PASS" if ok else "FAIL")
    return 0 if ok else 1


# ---------------------------------------------------------------- pdf letters
def pdf_check(transcript, pdf_text_path):
    """Every non-raster block's letters (spaces removed) must occur in the PDF text layer (spaces removed)."""
    layer = re.sub(r"\s+", "", Path(pdf_text_path).read_text(encoding="utf-8"))
    bad = skipped = 0
    for bid, b in transcript.items():
        if "raster" in b["flags"] or b["type"] == "num":
            skipped += 1
            continue
        cells = b["text"].split(" | ") if b["type"] in ("th", "tr") else [b["text"]]
        for cell in cells:
            if re.sub(r"\s+", "", cell) not in layer:
                bad += 1
                print(f"NOT IN PDF  {bid}  {cell}")
    print(f"{len(transcript) - skipped} blocks checked against the PDF text layer, {skipped} skipped "
          f"(raster/num), {bad} not found")
    print("PDF CHECK:", "PASS" if bad == 0 else "FAIL")
    return 0 if bad == 0 else 1


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--html", default=ROOT / "index.html")
    ap.add_argument("--transcript", default=ROOT / "docs" / "content-transcript.md")
    ap.add_argument("--self-test", action="store_true")
    ap.add_argument("--pdf-text")
    a = ap.parse_args()
    transcript = load_transcript(a.transcript)
    if a.self_test:
        return self_test(transcript)
    if a.pdf_text:
        return pdf_check(transcript, a.pdf_text)
    issues, found = compare(transcript, Path(a.html).read_text(encoding="utf-8"))
    return 0 if report(issues, transcript, found) == 0 else 1


if __name__ == "__main__":
    sys.exit(main())

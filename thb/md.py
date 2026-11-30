"""The conversion of the Markdown of a chapter into the Markdown of a volume.

Each ## heading of a chapter gets a number (2.3). Each bold statement head gets the number of its volume, its
chapter and its place in the chapter (spec 11.3): in P5, **Theorem (Name).** becomes Theorem P5.7.2 (Name) when
it is item 2 of chapter 7; in C1 it becomes Theorem C1.1.2.6.3 when it is item 3 of the chapter on Section 1.2.6. A line `Node: TA... · Lean: `Name`` under a
statement gets a link to the node on the site, the Lean status of the node and its literature state:
"· status: proved · literature: theorem". The writer never types the last two; if they are there, the builder
replaces them. A link to a path of the site (/node/TA.../) becomes a link to https://taocp.tamnd.com.
"""

from __future__ import annotations

import re

from .content import anchor
from .map import IDENT, SITE, Map, node_url

KINDS = ("Definition|Theorem|Proposition|Lemma|Corollary|Algorithm|Program|Analysis|Example|Counterexample|Remark|"
         "Conjecture|Hypothesis")

_FENCE = re.compile(r"^(`{3,}|~{3,})")
_MATH = re.compile(r"\$\$.*?\$\$|(?<![\\$])\$[^$\n]+\$", re.S)
_LINK = re.compile(r"(?<!!)\[((?:[^\[\]]|\[[^\]]*\])*)\]\(([^)\s]+)\)")
_STMT = re.compile(r"^\*\*(" + KINDS + r")((?: [a-z]+)?)(?: [PCX]?[0-9]+(?:\.[0-9]+)*)?((?: \((?:[^()]|\([^()]*\))*\))?)\.\*\*")
# Node: TA0000000A · Lean: `TAOCP.foo` · status: proved · literature: theorem (or Node: Algorithm 1.2.1E · ...)
NODE = re.compile(rf"^Node:\s*({IDENT}?)(?:\s*·\s*(.*?))?(?:\s*\(status: [a-z-]+\))?\s*$")
_FILLED = re.compile(r"\s*·?\s*\b(?:status|literature):\s*[a-z-]+")


def label_id(*parts: str) -> str:
    return "-".join(p for p in parts if p).replace("_", "-")


class Converter:
    """Converts the Markdown of one chapter for one volume."""

    def __init__(self, smap: Map):
        self.map = smap
        self.nodes: list[str] = []     # the tags of the Node lines, in order

    def resolve(self, dest: str, text: str) -> str:
        if dest.startswith("/") and not dest.startswith("//"):
            return f"[{text}]({SITE}{dest})"
        return f"[{text}]({dest})"

    def inline(self, s: str) -> str:
        """Links in one line of prose, outside code and mathematics."""
        keep: list[str] = []

        def hold(m: re.Match) -> str:
            keep.append(m.group(0))
            return f"\x00{len(keep) - 1}\x00"

        s = re.sub(r"`[^`\n]*`", hold, s)
        s = _MATH.sub(hold, s)
        s = _LINK.sub(lambda m: self.resolve(m[2], m[1]), s)
        while "\x00" in s:
            s = re.sub(r"\x00(\d+)\x00", lambda m: keep[int(m[1])], s)
        return s

    def node_line(self, ident: str, rest: str | None) -> str:
        """The Node line as the book prints it: a link to the node, the Lean name, the computed status and the
        literature state. A Node line can name the node by its book reference (Algorithm 1.2.1E, 1.2.6-(21)); the builder prints
        the tag when the map has it. "Lean: not yet stated" becomes the Lean name of the statement when the map
        has one."""
        if ident == "none":
            return f"[Node: none{' · ' + self.inline(rest) if rest else ''}]{{.node latex-cmd=\"hblean\"}}"
        tag = self.map.resolve(ident)
        if not tag:
            parts = [f"Node: {ident}"]
            if rest:
                parts.append(self.inline(_FILLED.sub("", rest).strip(" ·")))
            parts.append("not in the map yet")
            return f"[{' · '.join(p for p in parts if p)}]{{.node latex-cmd=\"hblean\"}}"
        self.nodes.append(tag)
        parts = [f"Node: [{tag}]({node_url(tag)})"]
        if rest:
            rest = _FILLED.sub("", rest).strip(" ·")
            st = self.map.nodes[tag].statement
            if st:
                rest = re.sub(r"Lean:\s*not yet stated", f"Lean: `{st}`", rest)
        if rest:
            parts.append(self.inline(rest))
        parts.append(f"status: {self.map.status(tag)}")
        lit = self.map.literature(tag)
        if lit:
            parts.append(f"literature: {lit}")
        return f"[{' · '.join(parts)}]{{.node latex-cmd=\"hblean\"}}"

    def page(self, md: str, *, shift: int, prefix: str, numbering: str | None = None, items: str = "",
             head_nums: list[str] | None = None) -> str:
        """Convert a page. `shift` moves every heading down (## becomes ### for shift 1). Headings get the
        identifier `prefix-<anchor>`. With `numbering` ("3"), each ## heading gets a number 3.1, 3.2, and each
        bold statement head the number `items` + chapter + its place in the chapter: with items "P0.",
        Definition P0.3.5 is item 5 of chapter 3. With `head_nums`, the ## headings get these numbers in place
        of 3.1, 3.2: a Solutions volume numbers each exercise as the book does, 1.2.6-42."""
        out, fence = [], None
        sec = stmt = 0
        for ln in md.split("\n"):
            f = _FENCE.match(ln)
            if f:
                fence = None if fence == f.group(1)[0] else (fence or f.group(1)[0])
                out.append(ln)
                continue
            if fence:
                out.append(ln)
                continue
            m = re.match(r"^(#{1,6}) +(.*?)\s*$", ln)
            if m:
                level = len(m.group(1))
                title = m.group(2)
                lab = label_id(prefix, anchor(title))
                if level > 2 and sec:   # a subsection: its anchor has the number of its section, so that each is unique
                    lab = label_id(prefix, str(sec), anchor(title))
                head = "#" * min(6, level + shift)
                if numbering and level == 2:
                    sec += 1
                    num = head_nums[sec - 1] if head_nums and sec <= len(head_nums) else f"{numbering}.{sec}"
                    out.append(f"{head} {self.inline(title)} {{#{lab} num=\"{num}\"}}")
                else:
                    out.append(f"{head} {self.inline(title)} {{#{lab}}}")
                continue
            m = _STMT.match(ln)
            if m and numbering:
                stmt += 1
                kind, more, name = m.group(1), m.group(2), m.group(3)
                num = f"{items}{numbering}.{stmt}"
                rest = ln[m.end():]
                lab = label_id(prefix, "st", str(stmt))
                head = f"[{kind}{more} {num}{self.inline(name)}.]{{latex-cmd=\"hbsthead\"}}"
                if not out or not out[-1].strip():   # a paragraph of its own: a little space above it
                    out.append("```{=latex}\n\\hbstskip\\hbnoindentnext\n```\n")
                out.append(f"[]{{#{lab}}}{head}{self.inline(rest)}")
                continue
            nm = NODE.match(ln)
            if nm:
                out.append(self.node_line(nm.group(1), nm.group(2)))
                continue
            lm = re.match(r"^\*?Lean:\*? (.*)$", ln)
            if lm:
                out.append(f"[Lean: {self.inline(lm.group(1))}]{{.node latex-cmd=\"hblean\"}}")
                continue
            out.append(self.inline(ln))
        return "\n".join(out)

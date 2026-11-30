"""The checks of `thb check` (spec 11.3, 11.4 and 11.8).

A fault fails the check:
- the map (tamnd/taocp) is not found;
- a volume has no volume.yaml, or the file has no title; its `level` is not a level of spec 11.3; a key of its
  `requires` does not resolve; a C or X volume has no `follows`;
- a section has a `level` that is not guide, prereq, core, advanced or research, or a `kind` that is not prereq,
  companion, solutions or survey; a section of a level other than guide has no `kind`; a section of a C volume
  does not have the kind companion or survey, and a file of an X volume does not have the kind solutions;
- a key of `requires` does not resolve: it must be P0 to P8 alone or with a chapter of the plan (P5.6), or C1 to
  C9 or X1 to X5 alone or with a section of TAOCP (C1.1.2.3);
- a key of `reads_with` is not `<source>:<place>` with a source of the map;
- a section of a C volume has a `follows` that is not the section of its chapter;
- a section does not have its parts as ### headings in the order of its kind:
  - prereq: Statement, Proof, Examples, Exercises, Lean, Notes and history; Proof and Lean may be left out;
  - companion: Overview, The ideas, Definitions, results and proofs, Algorithms and programs, The exercises, Lean,
    Notes and history; all seven;
  - survey: the parts of a companion section; only Overview and Notes and history are required;
  - solutions: The task, Hints, Solution, Check, Lean, Remarks; an informal exercise has The task, Discussion
    and Remarks, and a K9 exercise has The task, State of the problem, What is known and Lean;
- a solution file has no `ref`, a `ref` that is not <section>-<number> of its folder and file name, no
  `rating`, an `exkind` that is not K1 to K9 or informal, or more than one ## heading;
- an exercise (a numbered item under an Exercises or Problems heading, or in problems.md) does not start with
  its rating in the form of the book: [20], [M25] or [HM30];
- a quotation of the book (a fenced div `::: quote`) is not in the part Notes and history, or a volume has more
  than 20 of them;
- a section names a node that is open, refuted, proved-mod or proved-native, and its text does not say so in
  words ("open", "refuted", "hypothesis", "compiled evaluation");
- a section has no title, no status, a status that is not drafted, checked or reviewed, no drafted_by, or the
  status reviewed with an empty reviewed_by;
- a section does not open with a ## heading;
- a tag in `nodes` or on a Node line is not a node of the map, or the id of a Node line is neither a tag
  (TA and eight characters) nor a book reference in the forms of the map (Algorithm 1.2.1E, 1.2.1-(5),
  Theorem 1.2.4F, 1.1-def-algorithm) nor `none`;
- a tag in `nodes` or the id of a Node line is a reference in an old form (1.2.1-algE, 1.2.1-eq5); the message
  names the form of the map;
- in the parts Definitions, results and proofs and Algorithms and programs, a Node line of a block (a bold
  Definition, Theorem, Proposition, Lemma, Corollary, Algorithm, Program or Analysis) is not directly after its
  statement, or it has neither `· Lean:` nor `· see <section>`;
- in a section with the status checked or reviewed: a block has no Node line; a book reference names a section
  that has nodes in the map, and the map has no node with this reference; a node of the section (by `follows`)
  of kind definition, theorem, algorithm, program or analysis has no Node line in its chapter, or more than one;
- a key in `sources` is not a source of the map;
- a line starts with "Node:" and does not have the form of a Node line;
- a Node line marks a Lean name as "the statement only", and records/lean.json exists and does not have
  the name;
- an en dash, an em dash or a word of the banned list in the prose.

A warning does not fail the check:
- a volume.yaml has no level or requires, or a P volume has no spine;
- a prereq section has more than 40 exercises;
- a tag on a Node line is not in the `nodes` of its section;
- the Lean name on a Node line is not the lean.statement or lean.proof of the node;
- a theorem, proposition, lemma, corollary or algorithm has no Node line and no Lean line under it;
- in a section with the status drafted: the three faults of a checked section above about blocks, references
  and coverage;
- the map has no node of the five kinds for the section of a companion chapter, so the coverage of the
  section cannot be checked.

`thb coverage` prints, for each companion volume, the number of nodes of the five kinds that have a Node line
(explained) and the number that have none (not explained).
"""

from __future__ import annotations

import os
import re

from .content import C_VOLUMES, EXKINDS, KINDS, LEVELS, P_CHAPTERS, STATUSES, X_VOLUMES, Volume, front, read
from .map import COVER_KINDS, IDENT, TAG, Map, old_ref, ref_section
from .md import _FENCE, _STMT, NODE

BANNED = (r"\b(leverag(?:e|es|ed|ing)|showcas(?:e|es|ed|ing)|powerful|elegant(?:ly)?|seamless(?:ly)?|crucial(?:ly)?|"
          r"delv(?:e|es|ed|ing)|journey|landscape|tapestry|realm|intricate|pivotal|robust|underscores?|"
          r"notably|furthermore|moreover)\b")
_ANY_NODE = re.compile(rf"^(?:>\s*)?Node:\s*({IDENT})")


def _prose(t: str) -> str:
    p = re.sub(r"```.*?```|\$\$.*?\$\$|\$[^$\n]*\$|`[^`\n]*`", " ", t, flags=re.S)
    return re.sub(r"\]\([^)]*\)", "]", p)


def _style(rel: str, text: str, faults: list[str]):
    prose = _prose(text)
    for w in sorted(set(re.findall(BANNED, prose, flags=re.I))):
        faults.append(f"{rel}: style: the word '{w}'")
    if re.search("[\u2013\u2014]", prose):
        faults.append(f"{rel}: style: an en dash or an em dash")


def node_lines(body: str, offset: int = 0) -> list[tuple[int, str, str, bool]]:
    """The Node lines of a body outside code: (line, id, the rest of the line, quoted)."""
    out, fence = [], None
    for i, ln in enumerate(body.split("\n"), offset):
        f = _FENCE.match(ln)
        if f:
            fence = None if fence == f.group(1)[0] else (fence or f.group(1)[0])
            continue
        if fence:
            continue
        a = _ANY_NODE.match(ln)
        if a:
            out.append((i, a.group(1), ln.split("·", 1)[1].strip() if "·" in ln else "", ln.startswith(">")))
    return out


def _flag(strict: bool, faults: list[str], warns: list[str], msg: str):
    """A fault in a section with the status checked or reviewed, a warning in a draft."""
    (faults if strict else warns).append(msg)


def _old(where: str, ident: str, smap: Map) -> str:
    """The fault for a reference in an old form, with the form of the map and the tag when the map has one."""
    new = old_ref(ident)
    tag = smap.resolve(new)
    hint = f"'{tag}' (the tag of {new} in the map) or '{new}'" if tag else f"'{new}'"
    return f"{where} '{ident}', a book reference in an old form; write {hint}"


def _ref(where: str, ident: str, smap: Map, strict: bool, faults: list[str], warns: list[str]) -> str:
    """The tag of a tag or a book reference of a section. A reference in an old form is a fault. A reference of
    a section that has no node in the map yet is accepted, with no message: the coverage check reports the
    section as one that it cannot check. `where` begins the messages, as in "file:12: the Node line names"."""
    tag = smap.resolve(ident)
    if tag:
        return tag
    sec = ref_section(ident)
    if old_ref(ident):
        faults.append(_old(where, ident, smap))
    elif TAG.match(ident) or not sec:
        faults.append(f"{where} '{ident}', which is not in the map" if TAG.match(ident) else
                      f"{where} '{ident}', which is neither a tag nor a book reference in the forms of the map")
    elif any(n.section == sec for n in smap.nodes.values()):
        _flag(strict, faults, warns, f"{where} '{ident}': the map has nodes for Section {sec}, and none has this "
                                     f"reference")
    return ""


def _ident(rel: str, i: int, ident: str, smap: Map, strict: bool, faults: list[str], warns: list[str]) -> str:
    """The tag of the id of a Node line. A Node line names a node by its tag or by its book reference in the
    forms of the map (Algorithm 1.2.1E, 1.2.1-(5))."""
    return _ref(f"{rel}:{i}: the Node line names", ident, smap, strict, faults, warns)


def _body(rel: str, body: str, offset: int, fm_nodes: set, smap: Map, faults: list[str], warns: list[str],
          strict: bool = False):
    """The Node lines and the blocks of parts 3 and 4 (spec 11.3). In those parts each definition, theorem,
    lemma, corollary, algorithm, program and analysis is a block, and its Node line comes directly after its
    statement: after the bold head paragraph, and after the displays and the list items that continue it."""
    fence = None
    open_stmt = None     # (line, kind) of a theorem-like statement with no Node line yet, outside parts 3 and 4
    block = None         # [line, kind, directly]: an item of part 3 or 4 that waits for its Node line
    part = ""
    in_math = False

    def close_block():
        nonlocal block
        if block:
            _flag(strict, faults, warns, f"{rel}:{block[0]}: the {block[1]} has no Node line directly after its "
                                         f"statement")
        block = None

    for i, ln in enumerate(body.split("\n"), offset):
        f = _FENCE.match(ln)
        if f:
            fence = None if fence == f.group(1)[0] else (fence or f.group(1)[0])
            if block:
                block[2] = False
            continue
        if fence:
            continue
        st = ln.strip()
        if in_math:
            if st.endswith("$$"):
                in_math = False
            continue
        hm = re.match(r"^(#{1,6}) +(.*?)\s*$", ln)
        sm = _STMT.match(ln)
        if hm or sm:
            close_block()
            if open_stmt:
                warns.append(f"{rel}:{open_stmt[0]}: {open_stmt[1]} with no Node line")
            open_stmt = None
            if hm:
                if len(hm.group(1)) <= 3:
                    part = hm.group(2)
                continue
            if part in (RESULTS, ALGORITHMS) and sm.group(1) in BLOCK_KINDS:
                block = [i, sm.group(1), True]
            elif sm.group(1) in ("Theorem", "Proposition", "Lemma", "Corollary", "Algorithm"):
                open_stmt = (i, sm.group(1))
            continue
        if block and block[2]:
            if st.startswith("$$"):
                in_math = not (len(st) > 2 and st.endswith("$$"))
                continue
            if not st or re.match(r"^(?:[-*+]|\d+\.)\s", st):
                continue
        if re.match(r"^\*?Lean:", ln):
            open_stmt = None
            continue
        a = _ANY_NODE.match(ln)
        if not a and re.match(r"^(?:>\s*)?Node:", ln):
            faults.append(f"{rel}:{i}: a Node line without a tag")
            continue
        if not a:
            if block:
                block[2] = False
            continue
        ident = a.group(1)
        quoted = ln.startswith(">")
        if not quoted:
            open_stmt = None
            if block:
                if not block[2]:
                    faults.append(f"{rel}:{i}: the Node line of the {block[1]} of line {block[0]} is not directly "
                                  f"after its statement")
                block = None
                if ident != "none" and not re.search(r"·\s*(?:Lean:|see\s)", ln):
                    faults.append(f"{rel}:{i}: a Node line of part 3 or 4 without 'Lean: `Name`', "
                                  f"'Lean: not yet stated' or 'see <section>'")
            if ident == "none":
                continue
            if not NODE.match(ln):
                faults.append(f"{rel}:{i}: a Node line not of the form 'Node: TAG · Lean: `Name`'")
        elif ident == "none":
            continue
        tag = _ident(rel, i, ident, smap, strict, faults, warns)
        if not tag or quoted:
            continue
        node = smap.nodes[tag]
        if tag not in fm_nodes and ident not in fm_nodes:
            warns.append(f"{rel}:{i}: the node {tag} is not in the nodes of the front matter")
        names = re.findall(r"`([^`]+)`", ln)
        known = {n for n in (node.statement, node.proof) if n}
        for nm in names:
            if known and nm not in known:
                warns.append(f"{rel}:{i}: the Lean name {nm} is not the Lean name of {tag} in the map "
                             f"({', '.join(sorted(known))})")
        if smap.records is not None and "statement only" in ln:
            for nm in names:
                if nm not in smap.records:
                    faults.append(f"{rel}:{i}: the Lean name {nm} is marked as a statement, but it is not in "
                                  f"records/lean.json")
    close_block()
    if open_stmt:
        warns.append(f"{rel}:{open_stmt[0]}: {open_stmt[1]} with no Node line")


RESULTS = "Definitions, results and proofs"
ALGORITHMS = "Algorithms and programs"
# The items of parts 3 and 4 of a companion section: each is a block with a Node line directly after its statement.
BLOCK_KINDS = ("Definition", "Theorem", "Proposition", "Lemma", "Corollary", "Algorithm", "Program", "Analysis")
PARTS = {
    "prereq": ("Statement", "Proof", "Examples", "Exercises", "Lean", "Notes and history"),
    "companion": ("Overview", "The ideas", RESULTS, ALGORITHMS, "The exercises", "Lean", "Notes and history"),
    "survey": ("Overview", "The ideas", RESULTS, ALGORITHMS, "The exercises", "Lean", "Notes and history"),
    "solutions": ("The task", "Hints", "Solution", "Check", "Lean", "Remarks"),
    "informal": ("The task", "Hints", "Discussion", "Remarks"),
    "K9": ("The task", "State of the problem", "What is known", "Lean", "Remarks"),
}
OPTIONAL = {
    "prereq": {"Proof", "Lean"},
    "companion": set(),
    "survey": {"The ideas", RESULTS, ALGORITHMS, "The exercises", "Lean"},
    "solutions": set(),
    "informal": {"Hints"},
    "K9": {"Remarks"},
}
QUOTE_CAP = 20
_GRADE = re.compile(r"^\d+\.\s+\[(?:M|HM)?\d{1,2}\]\s")
_QUOTE = re.compile(r"^:{3,}\s*(?:quote\b|\{[^}]*\.quote\b)")
_P_REQ = re.compile(r"^(P[0-8])(?:\.([0-9]{1,2}))?$")
_CX_REQ = re.compile(r"^([CX])([0-9])(?:\.([0-9]+(?:\.[0-9]+)*))?$")
_READS = re.compile(r"^([A-Za-z][A-Za-z0-9+_-]*):(\S.*)$")
# The words that a section must have when it names a node in each state (spec 11.3 and 14.3).
_SAYS = {"conjecture": ("open", "conjecture"), "open": ("open",), "refuted": ("refuted",),
         "proved-mod": ("hypothes",), "proved-native": ("compiled evaluation",)}


def requires_ok(key: str) -> bool:
    """A key of `requires`: P0 to P8 alone or with a chapter of the plan, or C1 to C9 or X1 to X5 alone or with a
    section of TAOCP."""
    m = _P_REQ.match(key)
    if m:
        ch = m.group(2)
        return ch is None or 1 <= int(ch) <= P_CHAPTERS[m.group(1)]
    m = _CX_REQ.match(key)
    if m:
        n = int(m.group(2))
        return n in (C_VOLUMES if m.group(1) == "C" else X_VOLUMES)
    return False


def _headings(body: str) -> list[tuple[int, int, str]]:
    """The headings of a body outside code: (line index, level, text)."""
    out, fence = [], None
    for i, ln in enumerate(body.split("\n")):
        f = _FENCE.match(ln)
        if f:
            fence = None if fence == f.group(1)[0] else (fence or f.group(1)[0])
            continue
        if fence:
            continue
        m = re.match(r"^(#{1,6}) +(.*?)\s*$", ln)
        if m:
            out.append((i, len(m.group(1)), m.group(2)))
    return out


def part_set(s) -> str:
    """The key of PARTS for a section: its kind, or the exercise kind of a solution file when that kind has its
    own parts."""
    if s.kind == "solutions" and str(s.fm.get("exkind") or "") in ("informal", "K9"):
        return str(s.fm["exkind"])
    return s.kind


def _parts(rel: str, key: str, body: str, faults: list[str]):
    """The parts of spec 11.3 and 11.4, as ### headings in the order of PARTS."""
    parts = PARTS[key]
    found = [t for _, lv, t in _headings(body) if lv == 3 and t in parts]
    need = [p for p in parts if p not in OPTIONAL.get(key, set())]
    for p in need:
        if p not in found:
            faults.append(f"{rel}: a {key} section has no part '### {p}'")
    order = [parts.index(t) for t in found]
    if order != sorted(order) or len(set(found)) != len(found):
        faults.append(f"{rel}: the parts are not in the order {', '.join(parts)}")


def quotes(rel: str, body: str, offset: int, faults: list[str]) -> int:
    """The quotations of the book in a section: each must be in the part Notes and history (spec 11.3)."""
    n, part, fence, inside = 0, "", None, False
    for i, ln in enumerate(body.split("\n"), offset):
        f = _FENCE.match(ln)
        if f:
            fence = None if fence == f.group(1)[0] else (fence or f.group(1)[0])
            continue
        if fence:
            continue
        m = re.match(r"^(#{1,6}) +(.*?)\s*$", ln)
        if m:
            part = m.group(2)
            continue
        if _QUOTE.match(ln):
            n += 1
            inside = True
            if part != "Notes and history":
                faults.append(f"{rel}:{i}: a quotation of the book outside the part Notes and history")
        elif inside and re.match(r"^:{3,}\s*$", ln):
            inside = False
    return n


def _solution(rel: str, s, chapter_num: str, faults: list[str]):
    """The keys of a solution file (spec 11.4)."""
    fm = s.fm
    n = os.path.basename(s.path)[:-3]
    ref = str(fm.get("ref") or "")
    if not ref:
        faults.append(f"{rel}: the front matter has no ref")
    elif ref != f"{chapter_num}-{n}":
        faults.append(f"{rel}: the ref '{ref}' is not {chapter_num}-{n}, the folder and the file name")
    if not fm.get("rating") and fm.get("rating") != 0:
        faults.append(f"{rel}: the front matter has no rating")
    ek = fm.get("exkind")
    if ek and str(ek) not in EXKINDS:
        faults.append(f"{rel}: the exkind '{ek}' is not one of {', '.join(EXKINDS)}")
    if sum(1 for _, lv, _ in _headings(s.body) if lv == 2) > 1:
        faults.append(f"{rel}: a solution file has more than one ## heading")


def exercises(body: str, whole: bool = False) -> list[tuple[int, str]]:
    """The numbered items under an Exercises or Problems heading (or in all of `body` when `whole`)."""
    out, fence, inside = [], None, whole
    for i, ln in enumerate(body.split("\n")):
        f = _FENCE.match(ln)
        if f:
            fence = None if fence == f.group(1)[0] else (fence or f.group(1)[0])
            continue
        if fence:
            continue
        m = re.match(r"^(#{1,6}) +(.*?)\s*$", ln)
        if m:
            inside = whole or m.group(2).strip() in ("Exercises", "Problems")
            continue
        if inside and re.match(r"^\d+\.\s", ln):
            out.append((i, ln))
    return out


def _grades(rel: str, body: str, offset: int, faults: list[str], whole: bool = False) -> int:
    items = exercises(body, whole)
    for i, ln in items:
        if not _GRADE.match(ln):
            faults.append(f"{rel}:{i + offset}: an exercise with no rating [20], [M25] or [HM30]")
    return len(items)


def _says(rel: str, body: str, tags: set, smap: Map, faults: list[str]):
    """The text never claims more than the status (spec 11.3)."""
    prose = _prose(body).lower()
    for t in sorted(tags):
        if t not in smap.nodes:
            continue
        for state in {smap.literature(t), smap.status(t), smap.nodes[t].kind}:
            words = _SAYS.get(state)
            if words and not any(re.search(r"\b" + w, prose) for w in words):
                faults.append(f"{rel}: the node {t} is {state}, and the text does not say "
                              f"{' or '.join(repr(w) for w in words)}")


def _volume_meta(vrel: str, v: Volume, faults: list[str], warns: list[str]):
    for k in ("level", "requires"):
        if k not in v.meta:
            warns.append(f"{vrel}/volume.yaml: no {k}")
    if v.prereq and "spine" not in v.meta:
        warns.append(f"{vrel}/volume.yaml: no spine")
    if v.follows_book and not v.follows:
        faults.append(f"{vrel}/volume.yaml: no follows (the volume of TAOCP, its edition and its printing)")
    if v.level and v.level not in LEVELS:
        faults.append(f"{vrel}/volume.yaml: the level '{v.level}' is not one of {', '.join(LEVELS)}")
    for r in v.requires:
        if not requires_ok(r):
            faults.append(f"{vrel}/volume.yaml: the requires key '{r}' does not resolve")


def _keys(rel: str, s, smap: Map, faults: list[str]):
    lv = s.fm.get("level")
    if lv and str(lv) not in LEVELS:
        faults.append(f"{rel}: the level '{lv}' is not one of {', '.join(LEVELS)}")
    kind = s.kind
    if kind and kind not in KINDS:
        faults.append(f"{rel}: the kind '{kind}' is not one of {', '.join(KINDS)}")
    if not kind and s.level != "guide":
        faults.append(f"{rel}: the front matter has no kind (a section of level {s.level or 'none'})")
    for r in s.requires:
        if not requires_ok(r):
            faults.append(f"{rel}: the requires key '{r}' does not resolve")
    for r in s.reads_with:
        m = _READS.match(r)
        if not m:
            faults.append(f"{rel}: the reads_with key '{r}' is not of the form source:place")
        elif smap.exists and m.group(1) not in smap.papers:
            faults.append(f"{rel}: the reads_with source {m.group(1)} is not a source of the map")


_KIND_OF_SERIES = {"c": ("companion", "survey"), "x": ("solutions",), "p": ("prereq",)}


def check(volumes: list[Volume], smap: Map, root: str) -> tuple[list[str], list[str]]:
    faults: list[str] = []
    warns: list[str] = []
    if not smap.exists:
        faults.append(f"the map is not found at {smap.root} (give it with --map PATH)")
    for v in volumes:
        vrel = os.path.relpath(v.dir, root)
        vy = os.path.join(v.dir, "volume.yaml")
        if not os.path.exists(vy):
            faults.append(f"{vrel}: no volume.yaml")
        else:
            if not v.meta.get("title"):
                faults.append(f"{vrel}/volume.yaml: no title")
            _volume_meta(vrel, v, faults, warns)
        p = os.path.join(v.dir, "intro.md")
        if os.path.exists(p):
            _style(os.path.relpath(p, root), read(p), faults)
        n_quotes = 0
        for ch in v.chapters:
            ip = os.path.join(ch.dir, "intro.md")
            if os.path.exists(ip):
                _style(os.path.relpath(ip, root), read(ip), faults)
            pp = os.path.join(ch.dir, "problems.md")
            if os.path.exists(pp):
                prel = os.path.relpath(pp, root)
                ptext = read(pp)
                _style(prel, ptext, faults)
                pfm, pbody = front(ptext)
                _grades(prel, pbody, ptext[:len(ptext) - len(pbody)].count("\n") + 1, faults, whole=True)
            for s in ch.sections:
                rel = os.path.relpath(s.path, root)
                text = read(s.path)
                fm, body = front(text)
                offset = text[:len(text) - len(body)].count("\n") + 1
                _style(rel, text, faults)
                need = ("status", "drafted_by") if v.series == "x" else ("title", "status", "drafted_by")
                for k in need:
                    if not fm.get(k):
                        faults.append(f"{rel}: the front matter has no {k}")
                st = fm.get("status")
                if st and st not in STATUSES:
                    faults.append(f"{rel}: the status '{st}' is not one of {', '.join(STATUSES)}")
                if st == "reviewed" and not fm.get("reviewed_by"):
                    faults.append(f"{rel}: the status is reviewed and reviewed_by is empty")
                if not re.match(r"\s*## ", body):
                    faults.append(f"{rel}: a section must open with a ## heading")
                fm_nodes = {str(t) for t in fm.get("nodes") or []}
                if fm.get("node"):
                    fm_nodes.add(str(fm["node"]))
                strict = str(st or "") in ("checked", "reviewed")
                fm_tags = set()
                for t in sorted(fm_nodes):
                    if not smap.exists:
                        continue
                    tag = _ref(f"{rel}: the front matter names", t, smap, strict, faults, warns)
                    if tag:
                        fm_tags.add(tag)
                for k in fm.get("sources") or []:
                    if smap.exists and str(k) not in smap.papers:
                        faults.append(f"{rel}: the source {k} is not a source of the map")
                _keys(rel, s, smap, faults)
                if s.kind and s.kind not in _KIND_OF_SERIES[v.series] and s.level != "guide":
                    faults.append(f"{rel}: a section of a {v.label[0]} volume has the kind {s.kind}, not "
                                  f"{' or '.join(_KIND_OF_SERIES[v.series])}")
                if v.series == "c" and fm.get("follows") is not None and str(fm["follows"]) != ch.num:
                    faults.append(f"{rel}: follows '{fm['follows']}' is not {ch.num}, the section of its chapter")
                if v.series == "x":
                    _solution(rel, s, ch.num, faults)
                if s.kind in KINDS:
                    _parts(rel, part_set(s), body, faults)
                n_quotes += quotes(rel, body, offset, faults)
                n_ex = _grades(rel, body, offset, faults)
                if s.kind == "prereq" and n_ex > 40:
                    warns.append(f"{rel}: a prereq section with {n_ex} exercises (spec 11.7 asks for 20 to 40 "
                                 f"in a chapter)")
                if smap.exists:
                    _body(rel, body, offset, fm_nodes | fm_tags, smap, faults, warns, strict)
                    line_tags = {smap.resolve(x[1]) for x in node_lines(body)} - {""}
                    _says(rel, body, fm_tags | line_tags, smap, faults)
            if v.series == "c" and smap.exists:
                _chapter_coverage(os.path.relpath(ch.dir, root), ch, smap, faults, warns)
        if n_quotes > QUOTE_CAP:
            faults.append(f"{vrel}: {n_quotes} quotations of the book, more than the cap of {QUOTE_CAP}")
    return faults, warns


def _explained(ch, smap: Map) -> tuple[dict[str, int], int]:
    """The Node lines of a chapter: the number of lines for each tag, and the number of lines that name a book
    reference that the map does not have yet."""
    count: dict[str, int] = {}
    pending = 0
    for s in ch.sections:
        for _, ident, _, quoted in node_lines(s.body):
            if quoted or ident == "none":
                continue
            tag = smap.resolve(ident)
            if tag:
                count[tag] = count.get(tag, 0) + 1
            elif ref_section(ident) and not old_ref(ident):
                pending += 1
    return count, pending


def _chapter_coverage(crel: str, ch, smap: Map, faults: list[str], warns: list[str]):
    """Spec 11.3, Coverage: each node of the section of kind definition, theorem, algorithm, program or analysis
    has exactly one Node line in the chapter. A fault when the chapter is checked or reviewed, a warning in a
    draft. A section that the map has no node for yet cannot be checked, and that is a warning."""
    need = smap.section_nodes(ch.num)
    if not need:
        warns.append(f"{crel}: cannot check the coverage of Section {ch.num}: the map has no node of kind "
                     f"{', '.join(COVER_KINDS)} for it yet")
        return
    strict = ch.status in ("checked", "reviewed")
    count, _ = _explained(ch, smap)
    for n in sorted(need, key=lambda n: (n.ref, n.tag)):
        k = count.get(n.tag, 0)
        name = f"{n.tag} ({n.ref}, {n.kind})" if n.ref else f"{n.tag} ({n.kind})"
        if k == 0:
            _flag(strict, faults, warns, f"{crel}: the node {name} of Section {ch.num} has no Node line")
        elif k > 1:
            _flag(strict, faults, warns, f"{crel}: the node {name} of Section {ch.num} has {k} Node lines, not one")


# The sections of TAOCP that each companion volume follows (spec 11.2). C9 has no fixed list: its chapters are the
# sections that it has.
_SCOPE = {"C1": ("1",), "C2": ("2",), "C3": ("3",), "C4": ("4",), "C5": ("5",), "C6": ("6",),
          "C7": ("7", "7.1", "7.2.1"), "C8": ("7.2.2",), "C9": ()}


def in_scope(label: str, section: str) -> bool:
    """True when the section of TAOCP belongs to the companion volume: C7 has 7, 7.1 and 7.2.1 with their
    subsections, C8 has 7.2.2 and its subsections."""
    sec = section.rstrip("'")
    for p in _SCOPE.get(label, ()):
        if label == "C7" and p == "7":
            if sec == "7":
                return True
            continue
        if sec == p or sec.startswith(p + "."):
            return True
    return False


def coverage(volumes: list[Volume], smap: Map) -> list[dict]:
    """The coverage of each companion volume: the nodes of its sections of kind definition, theorem, algorithm,
    program or analysis that a Node line explains, the ones that no Node line explains yet, the written sections
    that the map has no node for, and the Node lines that name a book reference the map does not have yet."""
    out = []
    for v in volumes:
        if v.series != "c":
            continue
        written = {ch.num for ch in v.chapters}
        need = [n for n in smap.nodes.values() if n.kind in COVER_KINDS and
                (in_scope(v.label, n.section) or n.section in written)]
        count: dict[str, int] = {}
        pending = 0
        unchecked = []
        for ch in v.chapters:
            c, p = _explained(ch, smap)
            for t, k in c.items():
                count[t] = count.get(t, 0) + k
            pending += p
            if not smap.section_nodes(ch.num):
                unchecked.append(ch.num)
        done = sum(1 for n in need if count.get(n.tag))
        out.append({"volume": v.label, "explained": done, "not_explained": len(need) - done,
                    "sections": len(v.chapters), "unchecked": unchecked, "pending_refs": pending})
    return out


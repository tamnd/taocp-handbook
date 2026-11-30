"""The map of tamnd/taocp: the nodes of the blueprint, the paper records and the Lean records.

    blueprint/nodes/TA*.yaml   tag, ref, kind, section, title, lean.statement, lean.proof, hypotheses, literature
    papers/<Key>.yaml          key, title, authors, year, arxiv
    records/status.json        the status and the literature state of each node (optional, written by taocp status)
    records/lean.json          the Lean declarations that exist (optional)

The folder books/ of the handbook holds the records of the books and papers that the map does not have yet. A
record of the map wins over a record of books/ with the same key.

The status of a node comes from records/status.json when it has the node. Otherwise it is computed here, in a
simple form. With no records/lean.json, or with a node whose Lean statement is not in it, the status is
"unstated". records/lean.json is read in one of these forms:

    {"declarations": {"TAOCP.foo": {...}, ...}}
    {"decls": {"TAOCP.foo": {...}, ...}}           (the form that tamnd/taocp-lean writes)
    {"TAOCP.foo": {...}, ...}
    [{"name": "TAOCP.foo", ...}, ...]

A record is a status string, or an object that can have "status" (used as it is) and "sorry" (true when the
proof is not finished). records/status.json is {"nodes": {TAG: {...}}} or {TAG: {...}}, where a value is a
status string or an object with "status" and "literature".

The literature state of a node (theorem, claimed, conjecture or refuted) is independent of its Lean status. It
comes from records/status.json, then from the key `literature` of the node, then from its kind.

The map is read at a pinned commit (the commit of tamnd/taocp in EDITION) when the map folder is the top of a git
checkout that has the commit and its HEAD is another commit. Otherwise the files of the folder are read as they
are, and `pinned` says which of the two happened.
"""

from __future__ import annotations

import glob
import io
import json
import os
import subprocess
import tarfile
import re
from dataclasses import dataclass, field

import yaml

from .content import read

SITE = "https://taocp.tamnd.com"

LITERATURE = ("theorem", "claimed", "conjecture", "refuted")
_KIND_LITERATURE = {"conjecture": "conjecture", "open": "conjecture", "claim": "claimed", "theorem": "theorem",
                     "lemma": "theorem",
                     "reduction": "theorem", "example": "theorem", "counterexample": "theorem"}


def node_url(tag: str) -> str:
    return f"{SITE}/node/{tag}/"


def commit(path: str) -> str:
    try:
        return subprocess.run(["git", "-C", path, "rev-parse", "HEAD"], capture_output=True, text=True,
                              check=True).stdout.strip()
    except Exception:
        return ""


# The kinds of node that a companion section must explain, each with exactly one Node line (spec 11.3, Coverage).
COVER_KINDS = ("definition", "theorem", "algorithm", "program", "analysis")
TAG = re.compile(r"^TA[0-9A-Z]{8}$")
# A book reference in the forms of the map (spec 08): an equation 1.2.1-(5), an exercise 1.2.1-4, and an item with
# a letter, Algorithm 1.2.1E, Program 1.3.2M or Theorem 1.2.4F. An item that the book does not number has a name:
# the section, a hyphen, a short kind and a name, 1.1-def-algorithm.
SEC = r"[0-9]+(?:\.[0-9]+)*'?"
REF_KINDS = ("Algorithm", "Program", "Theorem", "Lemma", "Corollary", "Law", "Definition")
_REF = re.compile(rf"^(?:(?:{'|'.join(REF_KINDS)}) ({SEC})[A-Z][0-9]*|({SEC})-(?:\([0-9]+[a-z']*\)|[0-9]+|"
                  rf"[a-z][a-z0-9]*(?:-[A-Za-z0-9]+)+))$")
# The id of a Node line: a tag, a book reference or "none". Only an item with a letter has a space in its id.
IDENT = rf"(?:(?:{'|'.join(REF_KINDS)}) )?[^\s·,;]+"
# The old forms of a reference, which the handbook used before the map had its forms: 1.2.1-eq5, 1.2.1-algE,
# 1.3.2-progM, 1.2.4-thmF, 1.2.6-ex42. A Node line with one of them is a fault, with the form of the map as a hint.
_OLD_EQ = re.compile(rf"^({SEC})-eq([0-9]+[a-z']*)$")
_OLD_EX = re.compile(rf"^({SEC})-ex([0-9]+)$")
_OLD_ITEM = re.compile(rf"^({SEC})-(alg|prog|thm|lemma|lem|cor|law|def)([A-Z][0-9]*)$")
_OLD_KIND = {"alg": "Algorithm", "prog": "Program", "thm": "Theorem", "lemma": "Lemma", "lem": "Lemma",
             "cor": "Corollary", "law": "Law", "def": "Definition"}


def ref_section(ref: str) -> str:
    """The section of a book reference in the forms of the map: 1.2.1 for Algorithm 1.2.1E and for 1.2.1-(5).
    "" when the string is not a reference of the map."""
    m = _REF.match(ref)
    return (m.group(1) or m.group(2)) if m else ""


def old_ref(ref: str) -> str:
    """The form of the map of an old reference: Algorithm 1.2.1E for 1.2.1-algE, 1.2.1-(5) for 1.2.1-eq5. ""
    when the string is not an old reference."""
    m = _OLD_EQ.match(ref)
    if m:
        return f"{m.group(1)}-({m.group(2)})"
    m = _OLD_EX.match(ref)
    if m:
        return f"{m.group(1)}-{m.group(2)}"
    m = _OLD_ITEM.match(ref)
    if m:
        return f"{_OLD_KIND[m.group(2)]} {m.group(1)}{m.group(3)}"
    return ""


@dataclass
class Node:
    tag: str
    kind: str
    title: str
    statement: str    # the Lean name of the statement, "" if none
    proof: str        # the Lean name of the proof, "" if none
    hypotheses: list = field(default_factory=list)   # the tags of the named hypotheses that the proof takes
    literature: str = ""   # the key `literature` of the node, if any
    ref: str = ""     # the book reference, Algorithm 1.2.1E or 1.2.6-(21)
    section: str = ""   # the section of TAOCP, 1.2.6


@dataclass
class Paper:
    key: str
    title: str
    authors: list
    year: str
    arxiv: list

    def cite(self) -> str:
        """One line of a list of references, in Markdown."""
        bits = []
        if self.authors:
            bits.append(", ".join(str(a) for a in self.authors))
        bits.append(self.title)
        if self.year and str(self.year) not in self.title:
            bits.append(str(self.year))
        s = ". ".join(b.rstrip(".") for b in bits if b) + "."
        for a in self.arxiv:
            s += f" <https://arxiv.org/abs/{a}>"
        return s


@dataclass
class Map:
    root: str
    nodes: dict[str, Node] = field(default_factory=dict)
    papers: dict[str, Paper] = field(default_factory=dict)
    records: dict[str, object] | None = None   # None: no records/lean.json
    status_records: dict[str, object] = field(default_factory=dict)   # records/status.json
    pinned: str = ""   # the commit that the map was read at, "" when the files of the folder were read
    found: bool = False   # the folder blueprint/nodes exists (at the commit or in the folder)
    refs: dict[str, str] = field(default_factory=dict)   # book reference -> tag

    @property
    def exists(self) -> bool:
        return self.found or os.path.isdir(os.path.join(self.root, "blueprint", "nodes"))

    @classmethod
    def load(cls, root: str, books: str = "", at: str = "") -> "Map":
        """Read the map at `root`, at the commit `at` when it can (see the module notes). The records of `books`
        (a folder of paper records) fill the keys that the map lacks."""
        m = cls(root)
        files = _at_commit(root, at) if at else None
        if files is not None:
            m.pinned = at
        else:
            files = _folder(root)
        m.found = any(p == "blueprint/nodes" or p.startswith("blueprint/nodes/") for p in files) or \
            os.path.isdir(os.path.join(root, "blueprint", "nodes"))
        for p in sorted(files):
            base = os.path.basename(p)
            if not (p.startswith("blueprint/nodes/") and base.startswith("TA") and base.endswith(".yaml")):
                continue
            y = yaml.safe_load(files[p]) or {}
            lean = y.get("lean") or {}
            tag = str(y.get("tag") or base[:-5])
            ref = str(y.get("ref") or "")
            sec = str(y.get("section") or "")
            if not sec:
                sec = ref_section(ref)
            m.nodes[tag] = Node(tag, str(y.get("kind") or ""), str(y.get("title") or ""),
                                str(lean.get("statement") or ""), str(lean.get("proof") or ""),
                                [str(h) for h in y.get("hypotheses") or []], str(y.get("literature") or ""),
                                ref, sec)
            if ref:
                m.refs[ref] = tag
        texts = [files[p] for p in sorted(files) if p.startswith("papers/") and p.endswith(".yaml")]
        if books:
            texts += [read(p) for p in sorted(glob.glob(os.path.join(books, "*.yaml")))]
        for text in texts:
            y = yaml.safe_load(text) or {}
            key = str(y.get("key") or "")
            if not key or key in m.papers:
                continue
            arxiv = y.get("arxiv") or []
            m.papers[key] = Paper(key, str(y.get("title") or key), list(y.get("authors") or []),
                                  str(y.get("year") or ""), [str(a) for a in (arxiv if isinstance(arxiv, list) else [arxiv])])
        if "records/lean.json" in files:
            m.records = _records(json.loads(files["records/lean.json"]))
        if "records/status.json" in files:
            data = json.loads(files["records/status.json"])
            if isinstance(data, dict) and isinstance(data.get("nodes"), dict):
                data = data["nodes"]
            m.status_records = data if isinstance(data, dict) else {}
        return m

    def commit(self) -> str:
        return self.pinned or commit(self.root)

    def resolve(self, ident: str) -> str:
        """The tag of a Node line id: a tag, or a book reference that the map has. "" when the map has neither."""
        if ident in self.nodes:
            return ident
        return self.refs.get(ident, "")

    def section_nodes(self, section: str) -> list[Node]:
        """The nodes of a section of TAOCP whose kind a companion section must explain."""
        return [n for n in self.nodes.values() if n.section == section and n.kind in COVER_KINDS]

    def literature(self, tag: str) -> str:
        """The literature state: theorem, claimed, conjecture or refuted; "" for a definition."""
        rec = self.status_records.get(tag)
        if isinstance(rec, dict) and rec.get("literature"):
            return str(rec["literature"])
        n = self.nodes.get(tag)
        if n is None:
            return ""
        if n.literature:
            return n.literature
        return _KIND_LITERATURE.get(n.kind, "")

    def status(self, tag: str) -> str:
        rec = self.status_records.get(tag)
        if isinstance(rec, str) and rec:
            return rec
        if isinstance(rec, dict) and rec.get("status"):
            return str(rec["status"])
        n = self.nodes.get(tag)
        if n is not None and n.kind == "claim" and (self.records is None or n.statement not in self.records):
            return "claimed"
        if n is None or self.records is None or not n.statement or n.statement not in self.records:
            return "unstated"
        rec = self.records[n.statement]
        if isinstance(rec, str) and rec:
            return rec
        if isinstance(rec, dict) and rec.get("status"):
            return str(rec["status"])
        if n.proof and n.proof in self.records:
            prec = self.records[n.proof]
            if not (isinstance(prec, dict) and prec.get("sorry")):
                return "proved-mod" if n.hypotheses else "proved"
        if n.kind in ("conjecture", "open"):
            return "open"
        return "claimed" if n.kind == "claim" else "stated"


_MAP_PATHS = ("blueprint/nodes", "papers", "records")


def _folder(root: str) -> dict[str, str]:
    """The files of the map that thb reads, from the folder: relative path -> text."""
    out = {}
    for sub in _MAP_PATHS:
        for p in glob.glob(os.path.join(root, sub, "*")):
            if os.path.isfile(p) and p.endswith((".yaml", ".json")):
                out[os.path.relpath(p, root).replace(os.sep, "/")] = read(p)
    return out


def _at_commit(root: str, at: str) -> dict[str, str] | None:
    """The files of the map at the commit `at`, or None when the folder is not the top of a git checkout that has
    the commit, or when its HEAD is already the commit (then the folder is read)."""
    def git(*a, text=True):
        return subprocess.run(["git", "-C", root, *a], capture_output=True, text=text, check=True).stdout

    try:
        top = git("rev-parse", "--show-toplevel").strip()
        if os.path.realpath(top) != os.path.realpath(root):
            return None
        full = git("rev-parse", "--verify", "--quiet", f"{at}^{{commit}}").strip()
        if not full or full == git("rev-parse", "HEAD").strip():
            return None
        have = [p for p in _MAP_PATHS if git("ls-tree", "--name-only", full, p).strip()]
        out = {}
        if have:
            data = git("archive", "--format=tar", full, *have, text=False)
            with tarfile.open(fileobj=io.BytesIO(data)) as tf:
                for ti in tf.getmembers():
                    if ti.isfile() and ti.name.endswith((".yaml", ".json")):
                        out[ti.name] = tf.extractfile(ti).read().decode("utf-8")
            if "blueprint/nodes" in have and not any(k.startswith("blueprint/nodes/") for k in out):
                out["blueprint/nodes"] = ""
        return out
    except (subprocess.CalledProcessError, OSError, tarfile.TarError):
        return None


def _records(data) -> dict:
    for key in ("declarations", "decls"):
        if isinstance(data, dict) and isinstance(data.get(key), (dict, list)):
            data = data[key]
            break
    if isinstance(data, list):
        out = {}
        for r in data:
            if isinstance(r, str):
                out[r] = {}
            elif isinstance(r, dict) and r.get("name"):
                out[str(r["name"])] = r
        return out
    if isinstance(data, dict):
        return data
    return {}

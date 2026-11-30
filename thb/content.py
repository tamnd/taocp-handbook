"""The content of the handbook (spec 11.3).

The id of a volume is p0 to p8 for the prerequisite volumes, c1 to c9 for the companion volumes and x1 to x5 for
the Solutions volumes. The label of a volume is P0, C1 or X1. A volume folder content/<id>-<slug>/ has a
volume.yaml with number, title, subtitle, level, requires, and spine (P volumes) or follows (C and X volumes).

- In a P volume, a chapter is a folder NN-<slug>/ with an optional intro.md, one file NN-<slug>.md per section
  and an optional problems.md. The number of the chapter is NN.
- In a C volume, a chapter is a section of TAOCP, in a folder s1_2_6-<slug>/. The number of the chapter is the
  number of the TAOCP section, 1.2.6. The files of the chapter are as in a P volume.
- In an X volume, a chapter is a section of TAOCP, in a folder s1_2_6/ or s1_2_6-<slug>/. It has one file
  <n>.md per exercise of the section, for example 42.md, and an optional intro.md.

A section file has YAML front matter (title, follows, nodes, sources, reads_with, requires, level, kind, status,
drafted_by, reviewed_by), and its text starts with a ## heading. A solution file has the keys ref, node, rating,
markers, exkind, status, hints and drafted_by, and its title is "Exercise <ref>" when it has no title.
"""

from __future__ import annotations

import glob
import os
import re
from dataclasses import dataclass, field

import yaml

STATUSES = ("drafted", "checked", "reviewed")
LEVELS = ("guide", "prereq", "core", "advanced", "research")
KINDS = ("prereq", "companion", "solutions", "survey")
EXKINDS = ("K1", "K2", "K3", "K4", "K5", "K6", "K7", "K8", "K9", "informal")

# The chapters of each P volume in the plan of spec 11.1. `requires` keys are checked against it.
P_CHAPTERS = {"P0": 6, "P1": 9, "P2": 12, "P3": 11, "P4": 9, "P5": 12, "P6": 11, "P7": 12, "P8": 10}
C_VOLUMES = range(1, 10)
X_VOLUMES = range(1, 6)
SERIES = "pcx"


def read(path: str) -> str:
    with open(path, encoding="utf-8") as f:
        return f.read()


def front(text: str) -> tuple[dict, str]:
    """Split a Markdown file into its YAML front matter and its body."""
    if text.startswith("---\n"):
        end = text.find("\n---\n", 4)
        if end > 0:
            return yaml.safe_load(text[4:end]) or {}, text[end + 5:]
    return {}, text


_SLUG = re.compile(r"[^a-z0-9 -]")


def anchor(heading: str) -> str:
    """The anchor of a heading: lower case, spaces become hyphens, other punctuation goes."""
    s = _SLUG.sub("", heading.strip().lower())
    return re.sub(r" +", "-", s).strip("-")


def as_list(x) -> list[str]:
    if x is None or x == "":
        return []
    if isinstance(x, (list, tuple)):
        return [str(i) for i in x]
    return [str(x)]


def label_of(vid: str) -> str:
    """The label of a volume id: p3 is P3, c1 is C1, x4 is X4."""
    return vid[:1].upper() + vid[1:]


def section_key(num: str) -> tuple[int, ...]:
    """The sort key of a chapter number: "1.2.10" comes after "1.2.9"."""
    return tuple(int(x) for x in num.split("."))


@dataclass
class Section:
    path: str
    fm: dict
    body: str
    volume_level: str = ""

    @property
    def status(self) -> str:
        return str(self.fm.get("status") or "drafted")

    @property
    def title(self) -> str:
        if self.fm.get("title"):
            return str(self.fm["title"])
        if self.fm.get("ref"):
            return f"Exercise {self.fm['ref']}"
        return ""

    @property
    def level(self) -> str:
        """The level of the section, or the level of its volume."""
        return str(self.fm.get("level") or self.volume_level or "")

    @property
    def kind(self) -> str:
        return str(self.fm.get("kind") or "")

    @property
    def reads_with(self) -> list[str]:
        return as_list(self.fm.get("reads_with"))

    @property
    def requires(self) -> list[str]:
        return as_list(self.fm.get("requires"))


@dataclass
class Chapter:
    num: str          # the NN of the folder without its zero ("3"), or the TAOCP section ("1.2.6")
    slug: str
    dir: str
    title: str
    intro: str        # intro.md without its # title line
    sections: list[Section] = field(default_factory=list)
    problems: str = ""   # problems.md, if any

    @property
    def status(self) -> str:
        """The lowest status of its sections. A chapter with no sections is a draft."""
        if not self.sections:
            return "drafted"
        rank = min(STATUSES.index(s.status) if s.status in STATUSES else 0 for s in self.sections)
        return STATUSES[rank]

    @property
    def draft(self) -> bool:
        return self.status != "reviewed"

    @property
    def text(self) -> str:
        return "\n\n".join(s.body.strip("\n") for s in self.sections)


@dataclass
class Volume:
    id: str           # p0, c1 or x1
    dirname: str      # p0-guide
    dir: str
    title: str
    subtitle: str
    intro: str
    meta: dict = field(default_factory=dict)   # volume.yaml
    chapters: list[Chapter] = field(default_factory=list)

    @property
    def label(self) -> str:
        """P0 to P8, C1 to C9 or X1 to X5."""
        return label_of(self.id)

    @property
    def number(self) -> str:
        return self.label

    @property
    def index(self) -> int:
        """The place of the volume in the series: P0 to P8 are 0 to 8, C1 to C9 are 10 to 18, X1 to X5 are 21
        to 25."""
        k, n = self.sort_key
        return n + 10 * k

    @property
    def series(self) -> str:
        """p, c or x."""
        return self.id[:1].lower()

    @property
    def prereq(self) -> bool:
        return self.series == "p"

    @property
    def follows_book(self) -> bool:
        """A C or X volume: its chapters are the sections of TAOCP."""
        return self.series in "cx"

    @property
    def item_prefix(self) -> str:
        """The start of the number of an item: Theorem P5.7.2 in P5, Theorem C1.1.2.6.3 in C1."""
        return self.label + "."

    @property
    def sort_key(self) -> tuple[int, int]:
        return (SERIES.index(self.series), int(self.id[1:]))

    @property
    def slug(self) -> str:
        return self.dirname.split("-", 1)[1] if "-" in self.dirname else self.dirname

    @property
    def level(self) -> str:
        return str(self.meta.get("level") or "")

    @property
    def requires(self) -> list[str]:
        return as_list(self.meta.get("requires"))

    @property
    def spine(self) -> list[str]:
        return as_list(self.meta.get("spine"))

    @property
    def follows(self) -> str:
        """The volume of TAOCP, with its edition and printing, that a C or X volume follows."""
        return str(self.meta.get("follows") or "")

    @property
    def squares(self) -> list[float]:
        """The cover: one square per chapter, filled by its status."""
        fill = {"drafted": 0.25, "checked": 0.6, "reviewed": 1.0}
        return [fill.get(c.status, 0.0) for c in self.chapters]


def _intro(path: str) -> tuple[str, str]:
    """The title (its # line) and the rest of an intro.md."""
    if not os.path.exists(path):
        return "", ""
    _, body = front(read(path))
    lines = body.lstrip("\n").split("\n")
    if lines and lines[0].startswith("# "):
        return lines[0][2:].strip(), "\n".join(lines[1:]).strip("\n")
    return "", body.strip("\n")


_VDIR = re.compile(r"^(p[0-8]|c[1-9]|x[1-5])-")
_PDIR = re.compile(r"^([0-9][0-9])-(.+)$")
_SDIR = re.compile(r"^s([0-9]+(?:_[0-9]+)*)(?:-(.+))?$")
_EXFILE = re.compile(r"^([0-9]+)\.md$")


def chapter_dirs(vol: "Volume") -> list[tuple[str, str, str]]:
    """The chapter folders of a volume, in order: (number, slug, path)."""
    out = []
    for cdir in glob.glob(os.path.join(vol.dir, "*")):
        if not os.path.isdir(cdir):
            continue
        base = os.path.basename(cdir)
        if vol.follows_book:
            m = _SDIR.match(base)
            if m:
                out.append((m.group(1).replace("_", "."), m.group(2) or "", cdir))
        else:
            m = _PDIR.match(base)
            if m:
                out.append((str(int(m.group(1))), m.group(2), cdir))
    return sorted(out, key=lambda t: section_key(t[0]))


def section_files(vol: "Volume", cdir: str) -> list[str]:
    """The section files of a chapter: NN-<slug>.md, or <n>.md in an X volume, in order."""
    if vol.series == "x":
        found = [(int(m.group(1)), p) for p in glob.glob(os.path.join(cdir, "*.md"))
                 if (m := _EXFILE.match(os.path.basename(p)))]
        return [p for _, p in sorted(found)]
    return sorted(glob.glob(os.path.join(cdir, "[0-9][0-9]-*.md")))


def load_volume(d: str) -> Volume:
    vy = os.path.join(d, "volume.yaml")
    v = (yaml.safe_load(read(vy)) or {}) if os.path.exists(vy) else {}
    base = os.path.basename(d)
    vid = base.split("-", 1)[0]
    _, vintro = _intro(os.path.join(d, "intro.md"))
    slug = base.split("-", 1)[1] if "-" in base else base
    vol = Volume(vid, base, d, str(v.get("title") or slug.title()), str(v.get("subtitle") or ""), vintro, v)
    for num, cslug, cdir in chapter_dirs(vol):
        title, intro = _intro(os.path.join(cdir, "intro.md"))
        secs = []
        for sp in section_files(vol, cdir):
            fm, body = front(read(sp))
            secs.append(Section(sp, fm, body, vol.level))
        pp = os.path.join(cdir, "problems.md")
        problems = front(read(pp))[1].strip("\n") if os.path.exists(pp) else ""
        if not secs and not intro and not title:   # a chapter of the plan with nothing written yet
            continue
        if not title:
            title = cslug.replace("-", " ").capitalize() if cslug else f"Section {num}"
        vol.chapters.append(Chapter(num, cslug, cdir, title, intro, secs, problems))
    return vol


def load(content: str) -> list[Volume]:
    out = []
    for d in sorted(glob.glob(os.path.join(content, "*"))):
        if os.path.isdir(d) and _VDIR.match(os.path.basename(d)):
            out.append(load_volume(d))
    return sorted(out, key=lambda v: v.sort_key)

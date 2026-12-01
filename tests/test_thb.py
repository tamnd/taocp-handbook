"""Tests of thb on the small volume in tests/fixture. They do not need Tectonic. One test needs pandoc and is
skipped without it.

    python -m unittest discover -s tests
    python -m pytest tests
"""

from __future__ import annotations

import io
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))

from thb import number  # noqa: E402
from thb.__main__ import main  # noqa: E402
from thb.book import Book, out_name  # noqa: E402
from thb.check import check, coverage, in_scope  # noqa: E402
from thb.content import load, read  # noqa: E402
from thb.map import Map, old_ref, ref_section  # noqa: E402

FIXTURE = os.path.join(HERE, "fixture")
CONTENT = os.path.join(FIXTURE, "content")
MAP = os.path.join(FIXTURE, "map")


class Tmp(unittest.TestCase):
    """A copy of the fixture that a test can change."""

    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        shutil.copytree(FIXTURE, os.path.join(self.tmp, "fixture"))
        self.content = os.path.join(self.tmp, "fixture", "content")
        self.map = os.path.join(self.tmp, "fixture", "map")

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def write(self, rel: str, text: str):
        p = os.path.join(self.content, rel)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, "w", encoding="utf-8") as f:
            f.write(text)


class TestParse(unittest.TestCase):
    def test_books(self):
        m = Map.load(MAP)
        self.assertNotIn("Vel06", m.papers)
        b = Book(CONTENT, MAP)    # the folder books/ next to content/ fills the keys that the map lacks
        self.assertEqual(b.map.papers["Vel06"].title, "How to prove it")
        self.assertNotEqual(b.map.papers["Knu97"].title, "A record that the map record replaces")

    def test_volumes(self):
        p0, c1, x1 = load(CONTENT)    # the P volumes come first, then C, then X
        self.assertEqual((p0.id, p0.label, p0.dirname, p0.prereq, p0.item_prefix), ("p0", "P0", "p0-pre", True, "P0."))
        self.assertEqual((c1.id, c1.label, c1.dirname, c1.title, c1.subtitle, c1.item_prefix),
                         ("c1", "C1", "c1-test", "Test", "A small companion volume for the tests", "C1."))
        self.assertEqual((c1.level, c1.requires, c1.follows_book), ("core", ["P0.2", "P5.12"], True))
        self.assertTrue(c1.follows.startswith("Volume 1"))
        self.assertEqual([p0.index, c1.index, x1.index], [0, 11, 21])
        self.assertEqual([c.num for c in c1.chapters], ["1.1", "1.2"])
        first, second = c1.chapters
        self.assertEqual(first.title, "The first chapter")
        self.assertEqual(second.title, "Second")
        self.assertEqual(len(first.sections), 2)
        s = first.sections[0]
        self.assertEqual(s.fm["nodes"], ["TA0000000A", "Algorithm 1.1E"])
        self.assertEqual((s.level, s.kind, s.reads_with, s.requires),
                         ("core", "companion", ["GKP94:4.1"], ["P0.5", "C1.1.2"]))
        self.assertEqual(second.sections[0].level, "guide")
        self.assertEqual((first.status, first.draft), ("reviewed", False))
        self.assertEqual((second.status, second.draft), ("drafted", True))
        self.assertIn("[M20] Show by induction", p0.chapters[0].problems)
        self.assertEqual(p0.chapters[0].sections[0].level, "prereq")   # from volume.yaml
        self.assertEqual([c.num for c in p0.chapters], ["1"])

    def test_solutions(self):
        x1 = load(CONTENT)[2]
        (ch,) = x1.chapters
        self.assertEqual((ch.num, ch.title), ("1.1", "Section 1.1"))
        # the exercise files are in the order of their numbers: 10 comes after 2
        self.assertEqual([os.path.basename(s.path) for s in ch.sections], ["1.md", "2.md", "10.md"])
        self.assertEqual(ch.sections[0].title, "Exercise 1.1-1")

    def test_out_name(self):
        p0, c1, _ = load(CONTENT)
        self.assertEqual(out_name(c1, "0.1.0"), "taocp-handbook-c1-test-0.1.0")
        self.assertEqual(out_name(p0, "0.1.0"), "taocp-handbook-p0-pre-0.1.0")


class TestStatus(unittest.TestCase):
    def test_with_records(self):
        m = Map.load(MAP)
        self.assertEqual(m.status("TA0000000A"), "proved")
        self.assertEqual(m.status("TA0000000B"), "open")
        self.assertEqual(m.status("TA0000000C"), "unstated")
        self.assertEqual([m.literature(t) for t in ("TA0000000A", "TA0000000B", "TA0000000C")],
                         ["theorem", "conjecture", "theorem"])

    def test_decls_and_hypotheses(self):
        # The form that tamnd/taocp-lean writes has the key "decls". A node with hypotheses is proved-mod.
        with tempfile.TemporaryDirectory() as d:
            root = os.path.join(d, "map")
            shutil.copytree(MAP, root)
            with open(os.path.join(root, "records", "lean.json"), "w") as f:
                f.write('{"commit": "x", "decls": {"TAOCP.Euclid": {"axioms": []}, "TAOCP.euclid": {}}}')
            with open(os.path.join(root, "blueprint", "nodes", "TA0000000A.yaml"), "a") as f:
                f.write("hypotheses:\n- TA0000000B\n")
            m = Map.load(root)
            self.assertEqual(set(m.records), {"TAOCP.Euclid", "TAOCP.euclid"})
            self.assertEqual(m.status("TA0000000A"), "proved-mod")

    def test_status_json(self):
        # records/status.json wins over the computed status and over the kind of the node
        with tempfile.TemporaryDirectory() as d:
            root = os.path.join(d, "map")
            shutil.copytree(MAP, root)
            with open(os.path.join(root, "records", "status.json"), "w") as f:
                f.write('{"nodes": {"TA0000000C": {"status": "stated", "literature": "claimed"}, '
                        '"TA0000000A": "proved-native"}}')
            m = Map.load(root)
            self.assertEqual((m.status("TA0000000C"), m.literature("TA0000000C")), ("stated", "claimed"))
            self.assertEqual(m.status("TA0000000A"), "proved-native")

    def test_without_records(self):
        with tempfile.TemporaryDirectory() as d:
            shutil.copytree(MAP, os.path.join(d, "map"), ignore=shutil.ignore_patterns("records"))
            m = Map.load(os.path.join(d, "map"))
            self.assertIsNone(m.records)
            self.assertEqual({m.status(t) for t in m.nodes}, {"unstated"})


class TestMarkdown(unittest.TestCase):
    def setUp(self):
        self.book = Book(CONTENT, MAP)
        self.md, self.stats = self.book.markdown(self.book.volume("C1"))
        self.pmd, _ = self.book.markdown(self.book.volume("P0"))
        self.xmd, _ = self.book.markdown(self.book.volume("x1"))

    def test_numbers(self):
        # items are numbered by volume, chapter and place in the chapter (spec 11.3)
        self.assertIn('# The first chapter {#vc1-c1-1 num="1.1"}', self.md)
        self.assertIn('## The start {#vc1-c1-1-the-start num="1.1.1"}', self.md)
        self.assertIn('## More {#vc1-c1-1-more num="1.1.2"}', self.md)
        self.assertIn("[Theorem C1.1.1.1 (Euclid).]", self.md)
        self.assertIn("[Definition C1.1.1.2.]", self.md)
        self.assertIn("[Conjecture C1.1.1.4 (the test problem).]", self.md)
        self.assertIn("[Lemma C1.1.2.1.]", self.md)
        self.assertIn("[Definition P0.1.1.]", self.pmd)
        self.assertIn("[Proposition P0.1.2.]", self.pmd)
        self.assertIn("## Problems", self.pmd)

    def test_exercise_numbers(self):
        # a Solutions volume numbers each exercise as the book does
        self.assertIn('## The algorithm stops {#vx1-c1-1-the-algorithm-stops num="1.1-1"}', self.xmd)
        self.assertIn('num="1.1-10"}', self.xmd)
        self.assertLess(self.xmd.index('num="1.1-2"'), self.xmd.index('num="1.1-10"'))

    def test_node_lines(self):
        self.assertIn("[Node: [TA0000000A](https://taocp.tamnd.com/node/TA0000000A/) · Lean: "
                      "`TAOCP.Euclid` · status: proved · literature: theorem]{.node latex-cmd=\"hblean\"}",
                      self.md)
        # a status written in the source is replaced by the computed one
        self.assertIn("`TAOCP.Open` · status: open · literature: conjecture]", self.md)
        self.assertNotIn("status: proved · literature: theorem · status", self.md)
        self.assertIn("[Node: [TA0000000C](https://taocp.tamnd.com/node/TA0000000C/) · status: unstated · "
                      "literature: theorem]", self.md)
        self.assertEqual(self.stats["nodes"], 4)
        self.assertEqual([x["lean"] for x in self.stats["lean"]], ["TAOCP.Euclid", "TAOCP.euclidAlg", "TAOCP.Open", ""])

    def test_node_line_by_ref(self):
        # a Node line can name its node by the book reference; the builder prints the tag, and the Lean name of
        # the map in place of "not yet stated"
        self.assertIn("[Node: [TA0000000D](https://taocp.tamnd.com/node/TA0000000D/) · Lean: `TAOCP.euclidAlg` · "
                      "status: unstated]", self.md)
        conv_md = self.book.markdown(self.book.volume("C1"))[0]
        self.assertNotIn("not yet stated", conv_md)

    def test_draft_mark(self):
        self.assertEqual(self.md.count('::: {.draft latex-env="hbdraft"}'), 1)
        self.assertLess(self.md.index("# Second"), self.md.index(".draft"))

    def test_references(self):
        self.assertIn("- **Knu97**. Donald E. Knuth. The Art of Computer Programming", self.md)
        self.assertIn("<https://arxiv.org/abs/cs/0011047>", self.md)

    def test_pick(self):
        self.assertEqual(self.book.volume("p0").label, "P0")
        self.assertEqual(self.book.volume("c1").label, "C1")
        self.assertEqual(self.book.volume("X1").label, "X1")
        with self.assertRaises(KeyError):
            self.book.volume("C7")


class TestNumber(Tmp):
    def test_write(self):
        with redirect_stdout(io.StringIO()):
            changed = number.run(load(self.content), write=True)
        self.assertEqual(len(changed), 4)
        t = read(os.path.join(self.content, "c1-test", "s1_1-first", "01-start.md"))
        self.assertIn("**Theorem C1.1.1.1 (Euclid).**", t)
        self.assertIn("**Definition C1.1.1.2.**", t)
        self.assertTrue(t.startswith("---\ntitle: The start\n"))
        t = read(os.path.join(self.content, "c1-test", "s1_1-first", "02-more.md"))
        self.assertIn("**Conjecture C1.1.1.4 (the test problem).**", t)
        t = read(os.path.join(self.content, "p0-pre", "01-only", "01-one.md"))
        self.assertIn("**Definition P0.1.1.**", t)
        self.assertIn("**Proposition P0.1.2.**", t)
        with redirect_stdout(io.StringIO()):
            self.assertEqual(number.run(load(self.content), write=True), [])   # a second run changes nothing

    def test_dry_run(self):
        with redirect_stdout(io.StringIO()):
            changed = number.run(load(self.content), write=False)
        self.assertEqual(len(changed), 4)
        self.assertIn("**Definition.**", read(changed[0]))


class TestNumberCli(Tmp):
    def test_number_volume(self):
        args = ["number", "--map", self.map, "--content", self.content]
        code, out = self._cli(args + ["--write"])
        self.assertEqual(code, 2)                      # --write needs --volume
        self.assertIn("**Definition.**", read(os.path.join(self.content, "p0-pre", "01-only", "01-one.md")))
        code, out = self._cli(args + ["--volume", "c1", "--write"])
        self.assertEqual(code, 0)
        self.assertIn("**Definition.**", read(os.path.join(self.content, "p0-pre", "01-only", "01-one.md")))
        self.assertIn("**Definition C1.1.1.2.**", read(os.path.join(self.content, "c1-test", "s1_1-first", "01-start.md")))

    def _cli(self, argv):
        with redirect_stdout(io.StringIO()) as out, redirect_stderr(io.StringIO()):
            code = main(argv)
        return code, out.getvalue()


class TestCheck(Tmp):
    def faults(self):
        return check(load(self.content), Map.load(self.map), self.tmp)

    START = os.path.join("c1-test", "s1_1-first", "01-start.md")

    def edit(self, rel, old, new):
        t = read(os.path.join(self.content, rel))
        self.assertIn(old, t)
        self.write(rel, t.replace(old, new))

    def test_old_part_name(self):
        self.edit(self.START, "### Definitions, results and proofs", "### Results and proofs")
        faults, _ = self.faults()
        self.assertIn("01-start.md: a companion section has no part '### Definitions, results and proofs'",
                      "\n".join(faults))

    def test_block_node_line_directly_after(self):
        self.edit(self.START, "computes $\\gcd(m, n)$.\n\nNode: Algorithm 1.1E",
                  "computes $\\gcd(m, n)$.\n\nThe idea comes first.\n\nNode: Algorithm 1.1E")
        faults, _ = self.faults()
        self.assertIn("01-start.md:42: the Node line of the Algorithm of line 38 is not directly after its statement",
                      "\n".join(faults))

    def test_block_display_and_list_continue_the_statement(self):
        self.edit(self.START, "computes $\\gcd(m, n)$.\n\nNode: Algorithm 1.1E",
                  "computes $\\gcd(m, n)$:\n\n$$\nd = \\gcd(m, n).\n$$\n\n- input: $m, n$;\n- output: $d$.\n\n"
                  "Node: Algorithm 1.1E")
        faults, _ = self.faults()
        self.assertEqual(faults, [])

    def test_block_without_node_line(self):
        self.edit(self.START, "Node: Algorithm 1.1E · Lean: not yet stated\n", "")
        faults, _ = self.faults()
        text = "\n".join(faults)
        self.assertIn("01-start.md:38: the Algorithm has no Node line directly after its statement", text)
        # the chapter is reviewed, so the node of the map with no Node line is a fault too
        self.assertIn("s1_1-first: the node TA0000000D (Algorithm 1.1E, algorithm) of Section 1.1 has no Node line", text)

    def test_block_in_a_draft_is_a_warning(self):
        self.edit(self.START, "Node: Algorithm 1.1E · Lean: not yet stated\n", "")
        self.edit(self.START, "status: reviewed", "status: drafted")
        faults, warns = self.faults()
        self.assertEqual(faults, [])
        text = "\n".join(warns)
        self.assertIn("01-start.md:38: the Algorithm has no Node line directly after its statement", text)
        self.assertIn("the node TA0000000D (Algorithm 1.1E, algorithm) of Section 1.1 has no Node line", text)

    def test_block_node_line_needs_lean(self):
        self.edit(self.START, "Node: Algorithm 1.1E · Lean: not yet stated", "Node: Algorithm 1.1E")
        faults, _ = self.faults()
        self.assertIn("01-start.md:40: a Node line of part 3 or 4 without 'Lean: `Name`'", "\n".join(faults))

    def test_coverage_twice_and_see(self):
        rel = os.path.join("c1-test", "s1_1-first", "02-more.md")
        self.edit(rel, "### Notes and history", "**Theorem (again).** The same.\n\nNode: TA0000000A · Lean: "
                  "`TAOCP.Euclid`\n\n### Notes and history")
        faults, _ = self.faults()
        self.assertIn("the node TA0000000A (Theorem 1.1A, theorem) of Section 1.1 has 2 Node lines, not one",
                      "\n".join(faults))
        # a see line in place of the block counts
        self.edit(self.START, "Node: Algorithm 1.1E · Lean: not yet stated", "Node: Algorithm 1.1E · see Section 1.2")
        self.edit(rel, "Node: TA0000000A · Lean: `TAOCP.Euclid`\n\n### Notes", "Node: Theorem 1.2C · see C1.1.2\n\n"
                  "### Notes")
        faults, _ = self.faults()
        self.assertEqual(faults, [])

    def test_unknown_ref(self):
        self.edit(self.START, "Node: Algorithm 1.1E", "Node: Algorithm 1.1Z")
        faults, _ = self.faults()
        text = "\n".join(faults)
        self.assertIn("01-start.md:40: the Node line names 'Algorithm 1.1Z': the map has nodes for Section 1.1, and "
                      "none has this reference", text)
        self.assertIn("Node: Algorithm 1.1E", read(os.path.join(FIXTURE, "content", self.START)))

    def test_old_ref_is_a_fault(self):
        # the old form of a reference is a fault even in a draft, and the message names the tag and the form of
        # the map
        self.edit(self.START, "Node: Algorithm 1.1E", "Node: 1.1-algE")
        self.edit(self.START, "nodes: [TA0000000A, Algorithm 1.1E]", "nodes: [TA0000000A, 1.1-algE, 1.3-eq5]")
        self.edit(self.START, "status: reviewed", "status: drafted")
        faults, _ = self.faults()
        text = "\n".join(faults)
        self.assertIn("01-start.md:40: the Node line names '1.1-algE', a book reference in an old form; write "
                      "'TA0000000D' (the tag of Algorithm 1.1E in the map) or 'Algorithm 1.1E'", text)
        self.assertIn("01-start.md: the front matter names '1.1-algE', a book reference in an old form", text)
        self.assertIn("01-start.md: the front matter names '1.3-eq5', a book reference in an old form; write "
                      "'1.3-(5)'", text)
        rows = coverage(load(self.content), Map.load(self.map))
        self.assertEqual(rows[0]["pending_refs"], 0)

    def test_ref_forms(self):
        self.assertEqual(ref_section("Algorithm 1.2.1E"), "1.2.1")
        self.assertEqual(ref_section("Theorem 1.2.11.3A"), "1.2.11.3")
        self.assertEqual(ref_section("Program 1.3.2'M"), "1.3.2'")
        self.assertEqual(ref_section("1.2.1-(5)"), "1.2.1")
        self.assertEqual(ref_section("1.2.6-42"), "1.2.6")
        self.assertEqual(ref_section("1.1-def-algorithm"), "1.1")
        self.assertEqual(ref_section("1.2.1-algE"), "")
        self.assertEqual(ref_section("1.2.1-eq5"), "")
        self.assertEqual(old_ref("1.2.1-algE"), "Algorithm 1.2.1E")
        self.assertEqual(old_ref("1.2.1-eq5"), "1.2.1-(5)")
        self.assertEqual(old_ref("1.3.2-progM"), "Program 1.3.2M")
        self.assertEqual(old_ref("1.2.4-thmF"), "Theorem 1.2.4F")
        self.assertEqual(old_ref("1.2.6-ex42"), "1.2.6-42")
        self.assertEqual(old_ref("1.1-def-algorithm"), "")
        self.assertEqual(old_ref("Algorithm 1.2.1E"), "")

    def test_equation_ref_on_a_node_line(self):
        # an equation of a section with no node in the map yet: accepted, and counted as pending
        self.edit(self.START, "### Notes and history", "**Example (a sum).** A sum.\n\nNode: 1.3-(5) · Lean: not yet "
                  "stated\n\n### Notes and history")
        faults, _ = self.faults()
        self.assertEqual(faults, [])
        rows = coverage(load(self.content), Map.load(self.map))
        self.assertEqual(rows[0]["pending_refs"], 1)

    def test_cannot_check_coverage(self):
        self.write("c1-test/s1_4-later/01-later.md", "---\ntitle: Later\nfollows: \"1.4\"\nnodes: [Algorithm 1.4Q]\n"
                   "level: core\nkind: companion\nstatus: reviewed\ndrafted_by: writer\nreviewed_by: [reviewer]\n---\n"
                   "## Later\n\n### Overview\n\nText.\n\n### The ideas\n\nText.\n\n### Definitions, results and proofs\n\n"
                   "None.\n\n### Algorithms and programs\n\n**Algorithm (Q).** It sorts.\n\nNode: Algorithm 1.4Q · Lean: "
                   "not yet stated\n\n### The exercises\n\nNone.\n\n### Lean\n\nNone.\n\n### Notes and history\n\n"
                   "None.\n")
        faults, warns = self.faults()
        self.assertEqual(faults, [])
        self.assertIn("s1_4-later: cannot check the coverage of Section 1.4: the map has no node", "\n".join(warns))
        rows = coverage(load(self.content), Map.load(self.map))
        self.assertEqual(rows, [{"volume": "C1", "explained": 3, "not_explained": 0, "sections": 3,
                                 "unchecked": ["1.4"], "pending_refs": 1}])

    def test_coverage_counts(self):
        self.edit(self.START, "Node: Algorithm 1.1E · Lean: not yet stated\n", "")
        rows = coverage(load(self.content), Map.load(self.map))
        self.assertEqual((rows[0]["explained"], rows[0]["not_explained"]), (2, 1))

    def test_scope(self):
        self.assertTrue(in_scope("C1", "1.2.6"))
        self.assertTrue(in_scope("C1", "1.3.1'"))
        self.assertFalse(in_scope("C1", "2.3"))
        self.assertTrue(in_scope("C7", "7"))
        self.assertTrue(in_scope("C7", "7.2.1.3"))
        self.assertFalse(in_scope("C7", "7.2.2"))
        self.assertTrue(in_scope("C8", "7.2.2.1"))

    def test_map_at_commit(self):
        if not shutil.which("git"):
            self.skipTest("no git")
        root = self.map

        def git(*a):
            subprocess.run(["git", "-C", root, *a], check=True, capture_output=True)

        git("init", "-q")
        git("add", "-A")
        git("-c", "user.name=t", "-c", "user.email=t@example.invalid", "commit", "-q", "-m", "one")
        first = subprocess.run(["git", "-C", root, "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
        with open(os.path.join(root, "blueprint", "nodes", "TA0000000E.yaml"), "w") as f:
            f.write("tag: TA0000000E\nkind: theorem\nsection: \"1.1\"\n")
        git("add", "-A")
        git("-c", "user.name=t", "-c", "user.email=t@example.invalid", "commit", "-q", "-m", "two")
        m = Map.load(root, at=first)
        self.assertEqual((m.pinned, sorted(m.nodes)), (first, ["TA0000000A", "TA0000000B", "TA0000000C",
                                                                "TA0000000D"]))
        self.assertEqual(m.resolve("Algorithm 1.1E"), "TA0000000D")
        self.assertIn("Knu97", m.papers)
        self.assertIsNotNone(m.records)
        head = Map.load(root, at="0" * 40)   # a commit that the checkout does not have: the folder is read
        self.assertEqual((head.pinned, len(head.nodes)), ("", 5))

    def test_clean(self):
        faults, warns = self.faults()
        self.assertEqual(faults, [])
        self.assertEqual(warns, [])

    def test_faults(self):
        self.write("c1-test/s1_2-second/02-bad.md", "---\ntitle: Bad\nnodes: [TA0000000Y]\nsources: [Nope99]\n"
                   "status: done\ndrafted_by: writer\nlevel: guide\n---\n## Bad\n\n**Theorem.** A claim.\n\n"
                   "Node: TA0000000Z · Lean: `TAOCP.nothing`\n\nNode:\n")
        faults, _ = self.faults()
        text = "\n".join(faults)
        self.assertIn("02-bad.md:13: the Node line names 'TA0000000Z', which is not in the map", text)
        self.assertIn("the front matter names 'TA0000000Y', which is not in the map", text)
        self.assertIn("the source Nope99 is not a source of the map", text)
        self.assertIn("the status 'done' is not one of drafted, checked, reviewed", text)
        self.assertIn("02-bad.md:15: a Node line without a tag", text)

    def test_new_keys(self):
        self.write("c1-test/s1_2-second/02-keys.md", "---\ntitle: Keys\nnodes: []\nstatus: drafted\ndrafted_by: w\n"
                   "level: expert\nkind: lemma\nrequires: [P9.1, P0.7, P2.12, C1, C1.1.2.6, X5.7.2, C0, X6, 3.4, x]\n"
                   "reads_with: [GKP94:5.1, Nope99:1.2, GKP94]\n---\n## Keys\n")
        self.write("c1-test/s1_2-second/03-nokind.md", "---\ntitle: No kind\nnodes: []\nstatus: drafted\n"
                   "drafted_by: w\nlevel: core\n---\n## No kind\n")
        faults, _ = self.faults()
        text = "\n".join(faults)
        self.assertIn("the level 'expert' is not one of guide, prereq, core, advanced, research", text)
        self.assertIn("the kind 'lemma' is not one of prereq, companion, solutions, survey", text)
        for bad in ("P9.1", "P0.7", "C0", "X6", "3.4", "x"):
            self.assertIn(f"the requires key '{bad}' does not resolve", text)
        for good in ("P2.12", "'C1'", "C1.1.2.6", "X5.7.2"):
            self.assertNotIn(f"requires key {good}", text)
        self.assertIn("the reads_with source Nope99 is not a source of the map", text)
        self.assertIn("the reads_with key 'GKP94' is not of the form source:place", text)
        self.assertNotIn("GKP94:5.1", text)
        self.assertIn("03-nokind.md: the front matter has no kind", text)

    def test_volume_yaml(self):
        with open(os.path.join(self.content, "c1-test", "volume.yaml"), "w") as f:
            f.write("number: C1\ntitle: Test\nlevel: middle\nrequires: [P1.20]\n")
        faults, warns = self.faults()
        text = "\n".join(faults)
        self.assertIn("c1-test/volume.yaml: the level 'middle' is not one of", text)
        self.assertIn("c1-test/volume.yaml: the requires key 'P1.20' does not resolve", text)
        self.assertIn("c1-test/volume.yaml: no follows", text)
        self.assertNotIn("c1-test/volume.yaml: no spine", "\n".join(warns))

    def test_seven_parts(self):
        rel = os.path.join("c1-test", "s1_1-first", "01-start.md")
        t = read(os.path.join(self.content, rel))
        self.write(rel, t.replace("### The ideas", "### Ideas"))
        faults, _ = self.faults()
        self.assertIn("01-start.md: a companion section has no part '### The ideas'", "\n".join(faults))
        a, b = t.index("### Lean"), t.index("### Notes and history")
        self.write(rel, t[:a] + t[b:] + "\n" + t[a:b])
        faults, _ = self.faults()
        text = "\n".join(faults)
        self.assertIn("01-start.md: the parts are not in the order Overview, The ideas", text)
        # a survey may leave out the middle parts (02-more.md), and a prereq section Proof (01-one.md)
        self.assertNotIn("02-more.md", text)
        self.assertNotIn("01-one.md", text)

    def test_solution_parts(self):
        rel = os.path.join("x1-test", "s1_1", "1.md")
        t = read(os.path.join(self.content, rel))
        self.write(rel, t.replace("### Check", "### Test").replace("ref: 1.1-1", "ref: 1.1-3")
                   .replace("exkind: K1", "exkind: K10").replace("rating: 10\n", "")
                   + "\n## A second heading\n")
        faults, _ = self.faults()
        text = "\n".join(faults)
        self.assertIn("1.md: a solutions section has no part '### Check'", text)
        self.assertIn("1.md: the ref '1.1-3' is not 1.1-1, the folder and the file name", text)
        self.assertIn("1.md: the exkind 'K10' is not one of", text)
        self.assertIn("1.md: the front matter has no rating", text)
        self.assertIn("1.md: a solution file has more than one ## heading", text)
        # a K9 exercise and an informal exercise have parts of their own
        self.assertNotIn("2.md", text)
        self.assertNotIn("10.md", text)
        rel = os.path.join("x1-test", "s1_1", "10.md")
        self.write(rel, read(os.path.join(self.content, rel)).replace("### Discussion", "### Solution"))
        faults, _ = self.faults()
        self.assertIn("10.md: a informal section has no part '### Discussion'", "\n".join(faults))

    def test_kind_of_series(self):
        rel = os.path.join("x1-test", "s1_1", "1.md")
        self.write(rel, read(os.path.join(self.content, rel)).replace("kind: solutions", "kind: companion"))
        rel = os.path.join("c1-test", "s1_1-first", "01-start.md")
        self.write(rel, read(os.path.join(self.content, rel)).replace('follows: "1.1"', 'follows: "1.2.6"'))
        faults, _ = self.faults()
        text = "\n".join(faults)
        self.assertIn("1.md: a section of a X volume has the kind companion, not solutions", text)
        self.assertIn("01-start.md: follows '1.2.6' is not 1.1, the section of its chapter", text)

    def test_quote_place(self):
        rel = os.path.join("c1-test", "s1_1-first", "01-start.md")
        t = read(os.path.join(self.content, rel))
        self.write(rel, t.replace("### The ideas\n", "### The ideas\n\n::: {.quote page=\"5\"}\nA quotation.\n:::\n"))
        faults, _ = self.faults()
        self.assertIn("01-start.md:22: a quotation of the book outside the part Notes and history", "\n".join(faults))

    def test_quote_cap(self):
        rel = os.path.join("c1-test", "s1_1-first", "01-start.md")
        t = read(os.path.join(self.content, rel))
        self.write(rel, t + "\n" + "::: quote\nOne more.\n:::\n\n" * 20)
        faults, _ = self.faults()
        self.assertIn("c1-test: 21 quotations of the book, more than the cap of 20", "\n".join(faults))

    def test_ratings(self):
        rel = os.path.join("p0-pre", "01-only", "01-one.md")
        t = read(os.path.join(self.content, rel))
        self.write(rel, t.replace("1. [10] Compute", "1. Compute") + "\n### Exercises\n\n1. (A) Old.\n2. [HM45] New.\n")
        with open(os.path.join(self.content, "p0-pre", "01-only", "problems.md"), "a") as f:
            f.write("2. A problem with no rating.\n")
        faults, _ = self.faults()
        text = "\n".join(faults)
        self.assertIn("01-one.md:29: an exercise with no rating", text)
        self.assertIn("01-one.md:41: an exercise with no rating", text)
        self.assertNotIn("01-one.md:42:", text)
        self.assertIn("problems.md:4: an exercise with no rating", text)

    def test_claims_no_more_than_status(self):
        rel = os.path.join("c1-test", "s1_1-first", "02-more.md")
        self.write(rel, read(os.path.join(self.content, rel)).replace("The problem is open.", "It holds."))
        rel = os.path.join("x1-test", "s1_1", "2.md")
        self.write(rel, read(os.path.join(self.content, rel)).replace("is open on", "was solved on"))
        faults, _ = self.faults()
        text = "\n".join(faults)
        # the head "Conjecture" is not enough: the node is open, so the text must say "open"
        self.assertIn("02-more.md: the node TA0000000B is open, and the text does not say 'open'", text)
        self.assertIn("2.md: the node TA0000000B is open, and the text does not say 'open'", text)

    def test_statement_not_in_records(self):
        self.write("c1-test/s1_2-second/02-planned.md", "---\ntitle: Planned\nnodes: [TA0000000C]\nstatus: drafted\n"
                   "drafted_by: writer\nlevel: guide\n---\n## Planned\n\n**Theorem.** A claim.\n\n"
                   "Node: TA0000000C · Lean: `TAOCP.missing` (the statement only)\n")
        faults, _ = self.faults()
        self.assertIn("02-planned.md:12: the Lean name TAOCP.missing is marked as a statement, but it is "
                      "not in records/lean.json", "\n".join(faults))

    def test_section_rules(self):
        self.write("c1-test/s1_2-second/02-bad.md", "---\ntitle: Bad\nstatus: reviewed\ndrafted_by: writer\n"
                   "level: guide\nreviewed_by: []\n---\nNo heading here, and a dash — here.\n")
        faults, _ = self.faults()
        text = "\n".join(faults)
        self.assertIn("a section must open with a ## heading", text)
        self.assertIn("the status is reviewed and reviewed_by is empty", text)
        self.assertIn("an en dash or an em dash", text)

    def test_warnings(self):
        self.write("c1-test/s1_2-second/02-warn.md", "---\ntitle: Warn\nnodes: []\nstatus: drafted\ndrafted_by: writer\n"
                   "level: guide\n---\n## Warn\n\n**Theorem.** A claim.\n\n**Lemma.** Another claim.\n\n"
                   "Node: TA0000000A · Lean: `TAOCP.other`\n")
        faults, warns = self.faults()
        self.assertEqual(faults, [])
        text = "\n".join(warns)
        self.assertIn("02-warn.md:10: Theorem with no Node line", text)
        self.assertIn("the node TA0000000A is not in the nodes of the front matter", text)
        self.assertIn("the Lean name TAOCP.other is not the Lean name of TA0000000A", text)

    def test_no_map(self):
        faults, _ = check(load(self.content), Map.load(os.path.join(self.tmp, "nowhere")), self.tmp)
        self.assertTrue(faults[0].startswith("the map is not found"))


class TestCli(unittest.TestCase):
    def run_cli(self, argv):
        with redirect_stdout(io.StringIO()) as out, redirect_stderr(io.StringIO()):
            code = main(argv)
        return code, out.getvalue()

    def test_check(self):
        self.assertEqual(self.run_cli(["--map", MAP, "--content", CONTENT, "check"])[0], 0)
        self.assertEqual(self.run_cli(["check", "--map", MAP, "--content", CONTENT, "--volume", "C1"])[0], 0)
        self.assertEqual(self.run_cli(["check", "--map", MAP, "--content", CONTENT, "--volume", "p0,c1,x1"])[0], 0)

    def test_coverage(self):
        code, out = self.run_cli(["coverage", "--map", MAP, "--content", CONTENT])
        self.assertEqual(code, 0)
        self.assertEqual(out.strip(), "C1: 3 explained, 0 not explained; 2 sections written")

    def test_check_bad_map(self):
        code, out = self.run_cli(["check", "--map", os.path.join(HERE, "nowhere"), "--content", CONTENT])
        self.assertEqual(code, 1)
        self.assertIn("the map is not found", out)

    def test_check_bad_volume(self):
        with self.assertRaises(SystemExit):
            self.run_cli(["check", "--map", MAP, "--content", CONTENT, "--volume", "P9"])


@unittest.skipUnless(shutil.which("pandoc"), "pandoc is not installed")
class TestHtml(unittest.TestCase):
    def test_html(self):
        from thb import html
        book = Book(CONTENT, MAP)
        v = book.volume("C1")
        md, _ = book.markdown(v)
        with tempfile.TemporaryDirectory() as d:
            info = html.build(book, v, md, os.path.join(d, v.dirname), "0.1.0", "2026-11-30")
            self.assertTrue(info["html_ok"], info.get("error"))
            page = read(info["html"])
            self.assertIn("https://taocp.tamnd.com/node/TA0000000A/", page)
            self.assertIn("Theorem C1.1.1.1", page)
            self.assertIn("1.1.1 The start", page)
            idx = read(html.index(book, d, "0.1.0", "2026-11-30"))
            self.assertIn("c1-test/index.html", idx)


@unittest.skipUnless(shutil.which("pandoc"), "pandoc is not installed")
class TestLatex(unittest.TestCase):
    def test_pandoc(self):
        from thb.latex import pandoc_latex
        book = Book(CONTENT, MAP)
        md, _ = book.markdown(book.volume("C1"))
        tex = pandoc_latex(md)
        self.assertIn(r"\hbchapter{1.1}{The first chapter}{vc1-c1-1}", tex)
        self.assertIn(r"\hbsection{1.1.1}{The start}{vc1-c1-1-the-start}", tex)
        self.assertIn(r"\href{https://taocp.tamnd.com/node/TA0000000A/}{TA0000000A}", tex)
        self.assertIn(r"\hblean{", tex)
        self.assertEqual(tex.count(r"\begin{hbdraft}"), 1)


if __name__ == "__main__":
    unittest.main()

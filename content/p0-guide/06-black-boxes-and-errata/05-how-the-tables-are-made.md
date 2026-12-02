---
title: How the tables are made
sources: [Knu97]
requires: []
level: guide
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## How the tables are made

A table typed by hand drifts from the facts it reports, so nobody writes the rows of these two tables. Each table comes from records, and the records come from the Lean files and the ledger; a reader who knows the sources can therefore check any table without trusting its builder.

### The sources

| Table | Comes from |
|---|---|
| black boxes | the named hypotheses in `TAOCP/Library/Hypotheses.lean`, with their docstrings; the nodes of the map that use each one; the sections of the handbook that cite each one |
| errata | the ledger `errata/ledger.yaml` of `tamnd/taocp`, with only the details that the rule of disclosure allows |

At each release the builder of the handbook, `thb`, reads these sources and writes both tables, with the edition of the map that it used. The same records feed the pages `/learn/blackboxes/` and `/errata/` of the site.

At release v0.0.1 both sources are empty: the Lean code has no file `TAOCP/Library/Hypotheses.lean` yet, and the ledger has no entries. The builder does not yet write the tables, so what follows is the plan of spec 11.6; the release notes say when the builder starts to write them.

**Example P0.6.12.** A new use of a black box reaches its row without any editing. Suppose that a new node in Volume 3 uses the named hypothesis `TAOCP.Hyp.transfer` (an invented name). At the next index the map gets a new edge from the node to the hypothesis, and the count in the column "Used by" of its row goes up by one. Nobody edits the table.

**Example P0.6.13.** The rule of disclosure is applied by the builder too. Suppose that the owner sends a batch with three confirmed errata on a given day. The ledger records the date. After 90 days the next build of the site lists the three errata in full, and the next release of the handbook does the same. Before that, both show three items in the state "sent", with no details.

### Checking that a table is current

A table can be correct and still old. To tell the two apart, each table gives the edition of the map that it was built from: a short commit hash of `tamnd/taocp`, such as `c97f505`, and a date. To check a table:

1. Compare its edition with the edition on the site. If the site is newer, the site is the current source.
2. For the black boxes, open `TAOCP/Library/Hypotheses.lean` at the pinned commit of `tamnd/taocp-lean` and count the hypotheses. The count must match the rows.
3. For the errata, open `errata/ledger.yaml` and count the entries in each state. The counts must match the table.

If a count does not match, report it (Section 3.6): a table that does not match its records is a fault of the builder.

**Example P0.6.14.** Release v0.0.1 of the handbook was built from the map at edition `c97f505` and the Lean code at `68ab364`. Its table of black boxes has no rows. A reader looks for the file of hypotheses at the Lean commit and finds that it does not exist yet. The counts match, so the table is current for that edition.

**Example P0.6.15.** A mismatch is not always a fault. A reader finds one hypothesis in the Lean file, but the table of the handbook release has no row. The reader checks the dates and finds that the hypothesis was added after the release. The release is old, not wrong, and the site, built later, shows the row.

### Things to try

1. Choose one result that P2 proves and that TAOCP uses often. Explain in one sentence why it is not a black box (Section 6.1).
2. Compute $H_{20}$ and the four-term expansion of Section 6.1 for $n = 20$. Check that the difference is below $\frac{1}{120n^4}$. P5 teaches Euler-Maclaurin summation.
3. Compute $\binom{2n}{n}$ and $4^n/\sqrt{\pi n}$ for $n = 5$ and $n = 20$, and their ratio. Compare the ratio with $1 - \frac{1}{8n}$. P3 teaches the generating function $(1 - 4z)^{-1/2}$.
4. An erratum was sent on 2027-01-10 and Knuth has not posted it. From which date can the site list it in full? (Section 6.4.)
5. Say which state an item of the ledger has when its fix is already in Knuth's errata files (Section 6.4).
6. Name the two files that you would open to check that a table of a release is current (Section 6.5).

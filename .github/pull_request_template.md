## What this changes

Write one or two sentences.

## Milestone

Refers to tamnd/taocp#

## Checks

- [ ] `python3 scripts/style.py` prints nothing.
- [ ] `python -m thb check` reports 0 faults, with a checkout of tamnd/taocp at `../taocp`.
- [ ] `python -m unittest discover -s tests` passes, when the change touches `thb/`.
- [ ] The change has no text of the book. The `no-book-text` job passes.
- [ ] `CHANGELOG.md` has a line for each change that a reader can see.
- [ ] The pull request has one `area/*` label and one `type/*` label.

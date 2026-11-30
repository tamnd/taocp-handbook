# Changelog

All changes that a reader can see are in this file. The format follows Keep a Changelog. The four repositories of the project release the same version at the same time.

## Unreleased

### Added

- The outlines `outlines/p0.md` and `outlines/x1.md`: the six chapters of P0, the Guide, with their sections and pages, and the 40 sections of Volume 1 with their 861 exercises, the page plan of X1, its order of writing and its two print books.
- The writer's guide `docs/guide.md`: the rule of own words, the folders, the front matter, the parts of each kind of section, the Node lines, the writing rules, the check and the build.
- `thb` knows the three series of volumes: P0 to P8, the companion volumes C1 to C9, whose chapters are the sections of TAOCP, and the Solutions volumes X1 to X5, with one file per exercise.
- `thb check` checks the seven parts of a companion section, the six parts of a solution file, the keys `follows` and `ref`, the ratings of exercises in the form of the book, and the quotations of the book with their cap of 20 in a volume.
- In a Solutions volume, each exercise has the number of the book, for example 1.2.6-42.
- The builder `thb`, copied from `mhb` of tamnd/mmp-handbook, with the names of this project.
- The workflows `check` and `build`. The build makes the PDF, EPUB and HTML books on the runner, and attaches them to the release of a tag.
- The file `EDITION`, which pins the commits of tamnd/taocp and tamnd/taocp-lean.
- README, CONTRIBUTING, SECURITY and the licences: MIT for the builder and CC BY-SA 4.0 for the text.

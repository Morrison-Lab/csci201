# Agent notes

Knowledge from the CSCI 201 Claude project, kept in GitHub so it survives outside the project.
Nothing here renders on the site: the Quarto render list names only `.qmd` files.

- [project-memory.md](project-memory.md): the project's memory notes as of 2026-12-14 (decisions, standing rules from Ezra, and gotchas for driving PRs).
- [banner-catalog-202710.md](banner-catalog-202710.md): WWU Banner catalog extract behind the "Where 201 Fits" diagram.
- [main-ruleset.json](main-ruleset.json): the branch ruleset used for the repositories split out of mcs.

## Saved patches that were checked and not kept

The project's shared folder also held four patch files.
Each was checked on 2026-12-14 against its repository's current `main`, and none was kept, since every file each patch adds already exists there:

- `parked/ccds-36-exercises.patch` (acc, formerly ccds): all 14 exercise and solution files exist;
  7 match the patch exactly, 7 were edited since.
- `video-links/mcs-all.patch` (mcs): 57 of 61 files match exactly; the rest were edited since.
- `video-links/mcs-batch2.patch` (mcs): 28 of 29 files match exactly; the last was edited since.
- `mcsg-191/all-term-links.patch` (mcsg): superseded by the 13 merged batches of mcsg#191.
  It is also private assessment content, which must never go in this public repository.

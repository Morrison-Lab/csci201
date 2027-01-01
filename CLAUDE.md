# Claude Code Instructions

Project guidance for Claude Code (CLI, IDE, and the GitHub Action). The same conventions apply to GitHub Copilot --- see [`.github/copilot-instructions.md`](.github/copilot-instructions.md), which is the source of truth for style.

## Project context

`csci201` is the logistics shell for CSCI 201, Math for Computer Science:
the syllabus and the calendar.
Canvas holds the due dates.
The Canvas setup in the private grading repository sets them from `data/dates.yml`, which `tools/calendar.py` writes from `data/calendar.yml`.
The topic notes live in three sites:
logic, proofs, sets, functions, induction and recursion in [`Morrison-Lab/mcs`](https://github.com/Morrison-Lab/mcs),
functional programming in [`Morrison-Lab/ifp`](https://github.com/Morrison-Lab/ifp),
and relations, graphs, automata and trees in [`Morrison-Lab/dsc`](https://github.com/Morrison-Lab/dsc)
(split out of mcs on 2026-12-08).
The course-connections diagrams also link to the notes of later courses:
[`Morrison-Lab/acc`](https://github.com/Morrison-Lab/acc) (algorithmic computability and complexity),
[`Morrison-Lab/afl`](https://github.com/Morrison-Lab/afl) (automata and formal languages)
and [`Morrison-Lab/dsa`](https://github.com/Morrison-Lab/dsa) (data structures and algorithms).
Assessments are in the private `Morrison-Lab/mcsg`;
link to the notes' chapters with absolute URLs.
It was created from the [`qwt`](https://github.com/Morrison-Lab/qwt) website template on 2026-11-05
([mcs#60](https://github.com/Morrison-Lab/mcs/issues/60),
[mcs#94](https://github.com/Morrison-Lab/mcs/issues/94)).
This repository and its rendered site are public (made public 2026-11-15 06:01 UTC, [csci201#21](https://github.com/Morrison-Lab/csci201/pull/21)).

Authoritative style guides:

- [UCD-SERG Lab Manual](https://ucd-serg.github.io/lab-manual/) (source: <https://github.com/UCD-SERG/lab-manual>)
- [*Principles of Scientific Writing*](https://morrison-lab.github.io/psw/) (source: <https://github.com/Morrison-Lab/psw>), for prose

## Repository layout

- `index.qmd`, `chapters/`, `appendix-*.qmd` --- Quarto source pages
- `references.qmd` --- standalone reference page; excluded from the default website
  render (`!references.qmd` in `_quarto-website.yml`), so it isn't part of the
  normal site build
- `_quarto.yml`, `_quarto-website.yml` --- Quarto project + website config
- `_extensions/` --- vendored Quarto extensions (including `code-language-labels`, which labels each code block with its language in every output format;
  vendored from [`d-morrison/code-language-labels`](https://github.com/d-morrison/code-language-labels)),
  and `Morrison-Lab/rainbow-parens`, which colors matching brackets by nesting depth in HTML math and code
  (from [`Morrison-Lab/rainbow-parens`](https://github.com/Morrison-Lab/rainbow-parens);
  the weekly file sync updates it here),
  and `Morrison-Lab/racket-doc-links`, which links Racket names to their definitions in the [Racket documentation](https://docs.racket-lang.org/), as `code-link` does for R:
  names in inline code in every format, and names in racket code blocks in HTML and revealjs only;
  a name the page binds with one of the forms listed in [its README](https://github.com/Morrison-Lab/racket-doc-links#readme) is not linked (it expands no macros)
  (from [`Morrison-Lab/racket-doc-links`](https://github.com/Morrison-Lab/racket-doc-links);
  the weekly file sync updates it here).
  Since v0.2.0 it also links Python library names in python code blocks to the [Python documentation](https://docs.python.org/3/) the same way
- `tools/install-extensions.py`, `tools/install_extensions/` --- `pre-render` step that fetches `coatless-quarto/custom-callout` at a pinned commit, which is [under the AGPL 3.0 (csci201#32)](https://github.com/Morrison-Lab/csci201/issues/32), so it is not vendored.
  Vendored from [`Morrison-Lab/qwt`](https://github.com/Morrison-Lab/qwt) by `.github/workflows/sync-site-scaffolding.yml` (do not edit them here; edit them in qwt).
  The filters list the extension by path, because Quarto resolves an extension by name before the `pre-render` step runs
  <!-- removed-content-ok: this bullet replaces the old single-script bullet and keeps its facts (csci201#239) -->
- `latex-macros/` --- git submodule for shortcode/macro definitions (see `.gitmodules`)
- `R/`, `man/`, `DESCRIPTION`, `NAMESPACE` --- the project is also a small R package
- `references.bib` --- BibTeX bibliography
- `agent-notes/` --- the CSCI 201 Claude project's memory notes and saved reference extracts (Markdown, not rendered);
  working notes to verify before acting on them
- `offwhite.scss`, `theme-picker.html` --- the website's Light / Off-white / Parchment / Dark theme dropdown (`theme-picker.html` builds it, `offwhite.scss` styles the two tinted palettes);
  the choice is saved under `lds-theme` (reading the older `mln-theme` as a fallback).
  The slides and the other sites on this origin share it.
  The weekly file sync (`.github/workflows/sync-site-scaffolding.yml`)
  copies both from qwt, with `anchor-landing.html`, `anchor-index.py`, `revealjs-html-links.lua`, and `qwt-reveal-toggle.html`:
  edit them in [`Morrison-Lab/qwt`](https://github.com/Morrison-Lab/qwt), not here
- `page-navigation.html` --- HTML include (`format.html.include-after-body`) that adds floating previous/next arrows in the page margins and fixes navbar highlighting now that Home is in the sidebar; vendored from `Morrison-Lab/lbt` (a private repo, so not linked)
- `anchor-landing.html` --- HTML include (`format.html.include-after-body`) that keeps the reader's place while equations and images change the page height
  (the same file as in `Morrison-Lab/lds`).
  It also sends a link to an id that moved to another page on to that page, by looking the id up in `anchor-index.json`
- `anchor-index.py` --- vendored from [`Morrison-Lab/qwt`](https://github.com/Morrison-Lab/qwt) by `.github/workflows/sync-site-scaffolding.yml` (do not edit it here).
- `_extensions/Morrison-Lab/qwx/` --- the lab's shared filters, from [`Morrison-Lab/qwx`](https://github.com/Morrison-Lab/qwx) (do not edit them here;
  fix them in qwx, and the weekly file sync brings the change here).
  This site lists three of them by path in `_quarto.yml`.
  `slide-room.lua` leaves room below the last line of a scrolling slide.
  `a11y.lua` adds the fixes of the [WCAG 2.1 AA audit](https://github.com/Morrison-Lab/csci201/issues/203) to HTML pages.
  `cross-site-xrefs.lua` turns `@mcs:def-expression` or `[expression](@mcs:def-expression)` into a link to the page of mcs that holds the id now, read from mcs's published `anchor-index.json`,
  so a link to another lab site survives the id moving to another page.
  Write a link to another lab site that way, not as a `page.html#id` URL.
  The `post-render` step `anchor-index.py` writes this site's own `_site/anchor-index.json`, so other sites can link here as `@csci201:id`
- `styles.css` --- website styling; `styles-reveal.scss`, `qwt-reveal-toggle.html` (the same four-theme dropdown for slides), and the `revealjs-*.lua` filters drive the reveal.js slide output
- `data/course-connections.yml`, `tools/course_connections.py` --- the courses, topics and topic links of the "Connecting CSCI 201 to Other Courses" page (`chapters/course-connections.qmd`);
  the script writes the Mermaid diagrams and tables under `chapters/_subfiles/course-connections/` from the YAML,
  so edit the YAML and rerun it (`check-generated-files.yml`, gha's `check-generated-files`, fails on stale output).
  The script also writes the "Lecture Notes" navbar menu and sidebar section in `_quarto-website.yml`, after their `BEGIN lecture-notes-*` comments (each block runs to the next line indented less than its comment, so it stays last in its list),
  with one link per notes site that CSCI 201's topics link to (`notes_sites` in the YAML titles them).
  Each module's `number` (the order the course first teaches it) labels its box in the module diagram,
  and the script writes the numbers to `chapters/_module-numbers.yml`, from which `module-tags.lua` turns the calendar's `[sets]{.module}` tags into linked "(Module 4)"s.
  The script holds only `main()`.
  Each of its other functions is a module of the `tools/connections/` package, one function per file,
  with the paths and constants in `tools/connections/config.py`
- `data/calendar.yml`, `tools/calendar.py` --- the one place the course's dates are written.
  The script writes the Calendar page's table (`chapters/_subfiles/calendar/_table.qmd`),
  the Agendas page's days (`chapters/_subfiles/calendar/_agendas.qmd`, from each day's `title` and `agenda`),
  `data/dates.yml` (every keyed date, which the Canvas setup in mcsg reads through teaching-tools),
  `chapters/_subfiles/syllabus/_exam-coverage.qmd`
  (what each exam covers, from the YAML's `exams`;
  each exam's calendar cell links to its line,
  and the script fails when an exam covers a page that no earlier class links),
  `data/readings.json` (each homework's reading, from the YAML's `readings` and `homework`, which mcsg's `tools/homework_readings.py` reads)
  and `_variables.yml` (the same dates as text, used in prose as `{{< var dates.midterm-1.long >}}`,
  and each week's optional book sections, used in the syllabus schedule as `{{< var readings.w4 >}}`).
  The syllabus's schedule (`chapters/_subfiles/syllabus/_schedule.qmd`) is written by hand.
  The script fails when one of its weeks does not link the same notes pages as that week in the YAML.
  Never type a course date into a page: add a key in the YAML and use its variable.
  Each lecture topic's text ends with its module tag, such as `[sets]{.module}`,
  which the table shows once per week, on the week's own line.
  An item's key picks its column:
  a key that ends in `-due` or `-close`, and `syllabus-quiz`, go under Due,
  a key that ends in `-release` or `-open`, and a worksheet's, go under Handed out,
  and everything else goes under Class.
  `check-generated-files.yml` also fails when these outputs are stale.
  The script holds only `main()`.
  Each of its other functions is a module of the `tools/course_calendar/` package
  (not `calendar`, the name of a standard-library module), one function per file,
  with the paths and constants in `tools/course_calendar/config.py`
- `chapters/practice-exams.qmd`, `chapters/practice-exams/`, `chapters/_subfiles/practice-midterm-*/` --- the ungraded practice midterms and their solutions
  ([csci201#91](https://github.com/Morrison-Lab/csci201/issues/91)).
  They are public, so their sources live here and not in the grading repository;
  write each item new, and keep the graded exams' items out of them
- `chapters/labs.qmd`, `chapters/labs/` --- the Labs page lists the lab pages in `chapters/labs/`.
  Every `chapters/labs/lab*` file is machine-written: the grading repository's publish job writes the student copy after its checks and opens an `automated/sync-labs` PR here, and each sync replaces them.
  Edit a lab at its source, never here; only `chapters/labs/_metadata.yml` is edited here
- `data/outcomes.yml`, `tools/outcomes.py` --- the course outcomes, one entry per outcome with a stable `key`,
  its `modules` (ids from `data/course-connections.yml`) and its syllabus text
  ([csci201#218](https://github.com/Morrison-Lab/csci201/issues/218)).
  The script writes the syllabus list (`chapters/_subfiles/syllabus/_outcomes.qmd`) from the YAML, and `check-generated-files.yml` fails when it is stale.
  The site publishes the YAML at `data/outcomes.yml`, so other repositories can key objectives and items to it.
  Never rename a key.
  The script's helpers sit beside it, one function per file (`tools/outcomes_*.py`)
- `chapters/errata.qmd`, `data/errata.csv`, `tools/errata.py` --- the Corrections page, which lists the errors fixed in published pages of this site, mcs, ifp, and dsc
  ([csci201#204](https://github.com/Morrison-Lab/csci201/issues/204)).
  A PR that fixes an error readers may have seen takes the `errata` label (defined in all four repositories) and one line in its body:
  `Errata: [Page title](https://morrison-lab.github.io/<site>/<page>.html): what changed.`
  `.github/workflows/update-errata.yml` runs `python3 tools/errata.py --fetch` weekly, which rewrites the CSV from those PRs, and opens a PR with the change;
  `python3 tools/errata.py` alone writes the table under `chapters/_subfiles/errata/` from the CSV, and `check-generated-files.yml` fails when it is stale.
  A labeled PR with no well-formed `Errata:` line makes the fetch fail, so the list never silently drops a fix.
  `check-errata-label.yml` fails a PR that edits a page here and says neither: any other edit takes `Errata: none: <reason>` in its body.
  Start each line with `Errata:`, with no bullet or bold.
  The lab pages and the Corrections table are machine-written, so the check skips them.
  It also skips `references.qmd` and `appendix-document-metadata.qmd`, which the website does not render
- `images/` --- the syllabus's ABCD card (`abcd-card.pdf`) and the script that draws it (`abcd-card.py`)
- `.github/workflows/` --- CI workflow definitions
- `.github/scripts/` --- helper scripts used by workflows.
  `add-page-banners.py`, which adds the PR-preview banners, is vendored from [`Morrison-Lab/qwt`](https://github.com/Morrison-Lab/qwt) by `.github/workflows/sync-site-scaffolding.yml` (do not edit it here)
- `.github/instructions/` --- path-scoped Copilot rules that attach by file glob (see `.github/copilot-instructions.md`)
- `CONTRIBUTING.md` --- contributor guide
- `_site/`, `_freeze/`, `.quarto/` --- build artifacts (do not edit by hand)

## Instructor AI disclosure

The syllabus paragraph "My use of AI tools" (`chapters/_subfiles/syllabus/_deadlines-collaboration-honesty.qmd`) names each tool that wrote or reviewed the course materials, each linked to its official page.
When an AI tool that the paragraph does not yet name writes or reviews course materials for the instructor (the syllabus, pages, assessments and the code that builds them), add it, named and linked to its official product or documentation page, to that paragraph in the same PR.
A new model that runs inside a tool already listed needs no new entry.
The paragraph's general sentence may say "AI tools", but the list must name every tool, so never let "AI tools" stand in for the list.

## Style conventions

Mirrors [`.github/copilot-instructions.md`](.github/copilot-instructions.md). Key points:

- **Lists of 3+ items**: use bullet lists rather than comma-separated prose. Always leave a blank line before a markdown bullet list (especially in `.qmd` files).
- **Code chunks**: HTML output folds code by default: `_quarto-website.yml` sets `code-fold: true` (with `code-tools: true`, so readers can show all code at once), as rme does.
  Keep the default when the *output* (plot, table) is the point and the code is incidental.
  Set `#| code-fold: show` on tutorial code, short examples, code that is the main focus, and chunks where the console output is the main content.
- **R style**: respect `.lintr.R`. Run `lintr::lint_dir()` before declaring R changes done.
- **Navigation**: `_quarto-website.yml` defines a docked sidebar,
  because `page-navigation: true` builds its previous/next links from the sidebar.
  Add each new page to both the navbar and the sidebar, in the same order.
  Keep Home as the first sidebar entry and keep `page-navigation.html` included,
  which fixes the navbar highlighting that entry would otherwise break.
- **Quarto chunks**: prefer chunk options as YAML-style `#|` directives, not as inline `r, opt = val` arguments.

## Working in this repo

- **Don't edit generated files**: `README.md` is built from `README.Rmd`; `_site/` and `_freeze/` are build outputs.
- **Local preview**: `quarto preview` (live reload). Full build: `quarto render`. When verifying a single edited page, render just that page (`quarto render <file>.qmd --to html`) rather than the whole site --- the `/render` command is for the full build.
- **Submodules**: `latex-macros/` is the only git submodule (see `.gitmodules`). Run `git submodule update --init --recursive` after cloning.
- **Spell check**: words go in `inst/WORDLIST` (see `.github/workflows/check-spelling.yaml`). Update the wordlist instead of disabling the check.
- **Link check**: tuned in `lychee.toml`; prefer fixing broken links over adding exceptions.
- **Other CI checks**: `check-quarto-website.yml` runs gha's standard suite, which also verifies bibliography DOIs and flags non-standard characters, as in fp and dsc.
  Fix the flagged source rather than relaxing the check.
- **Annotation gate**: `annotation-gate.yml` fails a commit on any CI annotation, warnings included,
  so a warn-only check such as `check-ai-tells` still blocks a PR on lines it touches.
- **Dependencies**: Dependabot auto-updates the `latex-macros` submodule and GitHub Actions (see `.github/dependabot.yml`); don't bump those by hand unless a PR needs it.

## ai-config plugin

`.claude/settings.json` declares the `Morrison-Lab` marketplace (source:
[`Morrison-Lab/ai-config`](https://github.com/Morrison-Lab/ai-config)) and enables
its `ai-config@Morrison-Lab` plugin, along with the `posit-dev-skills` and `sembr`
marketplaces the qwt template also carries, matching
[`Morrison-Lab/qbt`](https://github.com/Morrison-Lab/qbt). Declaring is not
installing: a local session still needs `claude plugin install ai-config@Morrison-Lab`
once.
This declaration came from the qwt template.

## Pull request expectations

- Keep PRs scoped --- bug fixes shouldn't smuggle in refactors.
- Write commit messages and PR descriptions explaining the *why*, not just the *what*.
- Don't bypass CI failures (spell check, link check, lint, bibliography DOIs, non-standard chars) --- fix the underlying issue.
- Don't commit `_site/` or `_freeze/` changes unless that is genuinely the intent of the PR.

## Things to avoid

- Adding new top-level dependencies (R packages, Quarto extensions) without a clear reason;
  each dependency is one more thing to keep updated.
- Reformatting unrelated files.
- Inventing URLs or citations --- only use sources actually present in `references.bib` or explicitly provided.

<!-- ai-config:begin (managed by Morrison-Lab/ai-config scripts/wire-repo-config.py) -->
## Cross-project agent rules (ai-config)

This repository follows the maintainer's cross-project agent rules in
[Morrison-Lab/ai-config](https://github.com/Morrison-Lab/ai-config).
If your harness has not already loaded them (Claude Code loads them through
the ai-config plugin), read
[AGENTS.md](https://github.com/Morrison-Lab/ai-config/blob/main/AGENTS.md)
before starting work, and follow it alongside this file.
This file's own instructions add to those rules, and win only where they are
more specific.
<!-- ai-config:end -->

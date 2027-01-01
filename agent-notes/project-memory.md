# CSCI 201 project memory (agent notes)

A copy of the CSCI 201 Claude project's memory notes, taken 2026-12-14 so the knowledge lives in GitHub.
These are working notes written by agent sessions: verify anything that may have changed before acting on it.
Machine names, device and environment ids, and local paths were removed, because this repository is public.
Numbers such as "mcs PR 262" are pull requests in the named Morrison-Lab repository.

## Index and standing rules

- ccds was renamed to Morrison-Lab/acc, "Algorithmic Computability and Complexity" (2026-12-12).
  GitHub Pages has no redirects, so links were fixed per repository.
  Data-science plan: acc#73.
- Priority (Ezra, 2026-12-12): issue sweeps should focus on the repositories most closely tied to CSCI 201 (csci201, mcs, mcsg, dsc, ifp), not side repositories like ccds.
- Ezra (2026-12-12): term-link PRs are infra, so they carry the standing merge-when-clean grant;
  merge them without a card.
- Ezra (2026-12-12): term links must cover the maximal phrase (link "equivalence relation" whole, not "relation").
- Ezra (2026-12-13): never rely on memory for factual knowledge (for example textbook orders);
  look it up online and in mlr, and tell threads so.
- Coordinator lesson (2026-12-13): a thread reply ending "Next I'll ..." can be an empty promise.
  Check soon after whether the thread is still working, and nudge it if not.

## Agent tooling

- Cloud sessions have the ai-config plugin installed (about 250 skills), but the session's skill list shows only a few.
  Before saying "there's no skill for X", grep the plugin's skills/ folder and ai-config's shared/workflow/ and examples/.
  Load a found skill as `ai-config:<name>`.
  (2026-12-08: a session claimed no repo-setup skill existed; `configure-repo` and `examples/branch-rulesets/apply-all.sh` did.)
- Repo settings (rulesets, Pages, renames, descriptions) are admin-only: the cloud proxy refuses the writes.
  Use a Remote Control session on Ezra's machine;
  its brief must quote Ezra's words naming the repositories.
- Running commands on Ezra's Mac: use Remote Control on the Mac's GitHub folder (check list_devices first).
  A device-linked thread's shell is a Linux VM and cannot run the Mac's `claude`.
  Check a started session's environment names the machine asked for;
  if not, stop it.
  Ezra (2026-12-09): "remember this solution ... and try it before bothering me".
- Plugin updates are per machine and per scope: `claude plugin update ai-config@Morrison-Lab` touches user scope only.
  Project-scope copies need `cd <projectPath> && claude plugin update ai-config@Morrison-Lab --scope project`.
  Ezra (2026-12-08): "always do that instead of asking me to";
  run updates through Remote Control and never hand him the command.
  Rule and deny hook: ai-config PR 6570.
- WWU catalog: catalog.wwu.edu sits behind an AWS WAF JavaScript challenge for scripts.
  WWU's Banner catalog works with plain curl from a campus machine (`web4u.banner.wwu.edu/pls/wwis/bwckctlg.p_disp_course_detail?cat_term_in=202710&subj_code_in=CSCI&crse_numb_in=NNN`).
  Extract: [banner-catalog-202710.md](banner-catalog-202710.md).

## mcs repository split (decided by Ezra 2026-12-07)

- mcs keeps the core math: logic, proofs, sets, induction, loop invariants, recursion, recurrences.
- Morrison-Lab/fp (now ifp): Functional Programming, retitled "Introduction to Functional Programming (IFP)".
  Multilingual: Racket and R, in tabsets with `group="language"`.
- Morrison-Lab/dsc: Relations, Graphs, State Machines and Finite Automata, Trees.
- Plan doc: <https://claude.ai/artifact/KShnisqR5dmNGCHyowGqWP>
- Filtered mcs history was pushed straight to fp and dsc main (2026-12-08), because gha check-merge-drops and diff-scoped checks fail on imported history.
- Function, expression and algorithm definitions stay in mcs (chapters/functions.qmd);
  fp/ifp cite them.
  mds links mcs/functions.html#def-* about 150 times, so domain..composition stay in mcs.
- Moved chapter pages in mcs are JS redirects that keep the #id;
  anchor-landing forwards moved ids.
- Branch ruleset for the new repositories: [main-ruleset.json](main-ruleset.json) (POST it from Remote Control with Ezra's explicit words).
- dsc PR 4: each dsc chapter is a module of 3-6 pages;
  Racket replay is per page, so each page defines what its chunks use.
- fp PR 3: fp follows Mailund, *Functional Programming in R 4* (doi 10.1007/978-1-4842-9487-1);
  8 modules, 38 pages, unwritten ones are "Planned page" stubs.
- Racket runs in all three sites; mcs is the source of the engine.
- Ezra (2026-12-07): formatting-only changes (wrapping text in a callout, no wording change) count as infra.

## Cross-site definitions

- No div id is written twice in source across ifp, dsc and mcs (checked 2026-12-08). fp PR 5 and dsc PR 5 replaced includes of mcs units with citations, resolved by cross-page-refs.lua.
- Ezra (2026-12-08): link a term inline where the text uses it, `[operator](#def-operator)`;
  never add a "this page uses these definitions" list.
- Function senses: math function in mcs (def-function, rem-program-function);
  def-program-function and rem-method in ifp.
  Say "Racket function", not "procedure", except as a pseudocode keyword.
- Ezra (2026-12-08): exercise prompts say "Evaluate `expr` by hand" or "Predict", never "Guess", what code returns.
- def-discrete-mathematics is on the mcs home page (mcs PR 322);
  mcs's Sets page is over check-page-length's math cap.
- Linear algebra moved out of mds to Morrison-Lab/lads.
  mcs has no mds submodule since mcs PR 342: it cites other sites as `@mds:`/`@lads:`/`@vcods:`/`@sds:` ids.
  Find a page for an id in a site's gh-pages `anchor-index.json`.
- Local render in the cloud: Quarto 1.9.18 rejects `llms-txt`;
  comment it out for the local run only.

## acc (formerly ccds) scope

- About a fifth of ccds was data science;
  the rest is general theory of computation, read by CSCI 401/405/510, dsa, afl and dsc.
- Ezra chose "use acc" (2026-12-12): renamed to Morrison-Lab/acc (ccds PR 74).
  Link PRs: csci201 167, mcs 332, dsc 32.

## Course connections ("Where 201 Fits")

- chapters/course-connections.qmd (csci201 PR 68).
  Data: data/course-connections.yml;
  tools/course_connections.py writes the Mermaid files and table;
  CI fails on stale output.
- Shareable copy: <https://claude.ai/artifact/LLt2L6sN3Dnvfg87Q3S1dY> (static; rebuild by hand if the YAML changes).
- Catalog facts (Banner, term 202710): 201 needs 145 + calculus;
  305, 401 and 510 name 201 (or 301);
  25 courses name 305, including 405;
  none name 401.
- Link bases: named / sequence / inferred (dashed, with a quoted `why`).
- Modules have a teaching-order `number`;
  calendar tags `[id]{.module}` become linked "(Module N)" (csci201 PR 151).
  FP is Module 1.
  Open: the calendar has no week-3 functions lecture though the syllabus does.
- The "WWU courses" note is the shared Quarto extension Morrison-Lab/course-notes, vendored in mcs, ifp and dsc;
  update with `quarto add`, then copy into all three.
- Quarto shortcodes break grid tables; use a span and a Lua filter instead.
- Mermaid gotchas: a node id starting with "graph" breaks parsing;
  the page sets `theme: neutral`;
  lintr needs a mermaid knitr engine in .lintr.R.
- Ezra (2026-12-12, "Map only, no class time"): the mcs Counting page is optional reading, linked from chapters/topic-map.qmd (csci201 PR 169). csci201#63 (full CS103 coverage) stays open: gcd/Euclid/modular inverse and coloring/planarity/matchings are missing.

## Homework format (decided 2026-12-08)

- Homework and worksheets must be typed;
  Quarto recommended;
  LaTeX, Jupyter, Word/Google Docs equation editor allowed.
- Exceptions: a Disability Access Center accommodation, or a scan of handwritten work if tools break before a deadline.
  Hand-drawn diagrams are fine.
- Exams are handwritten, in class.
- Guide page: chapters/typesetting.qmd (csci201 PR 66), original text, credits Stanford CS103's Guide to LaTeX.

## Lean

- No mature Lean-to-prose converter exists (surveyed 2026-12-07).
  Decision: prose proofs stay hand-written; Lean is a CI-only check.
  mcs `lean/` holds Verbose Lean 4 proofs built by `check-lean.yml`; Verbose needs `open Verbose.NameLess` for induction.
  The cloud sandbox cannot reach Mathlib, so compile in CI.
- Lean Game Server (adam.math.hhu.de): the course uses the Natural Number Game (week 4 Lean lab);
  the Set Theory Game is optional practice (mcs PR 265, `rem-set-theory-game`).
  Live list: `curl https://adam.math.hhu.de/api/games`.
  Candidates noted: Reintroduction to Proofs (Verbose edition), Robo, Knights and Knaves, Number Theory, Program Verification.
- Paulson's "Why not just use Lean?" is linked in mcs rem-proofs-further-reading as one author's opinion (mcs PR 267).

## Merging and CI

- Auto mode sometimes refuses a squash-merge of an infra PR even under the standing grant;
  post a request_decision card naming the merge.
  When Ezra types `mwc`, the pinned-sha merge goes through.
- Ezra: a new gha check, an ai-config rule PR, and a PR that only adds references or citations count as infra.
- A new caller workflow needs a top-level `permissions:` block, or zizmor and CodeQL fail.
- Quarto sites with `code-link: true` need R packages downlit and xml2 in the gha `r-packages` list.
- Pages with docx output that use `\vecf` need `latex-macros/docx-vecf.lua` under `format.docx.filters`.
- A csci201 PR that links a new mcs `#id` gets a NOT_CLEAN review until mcs republishes (about 20 min);
  rerun the whole review run.
- Auto mode refuses a force-push to restart a branch after its PR merged;
  push to a fresh branch.
- `check-avoided-words` accepts only the bare `<!-- check-avoided-words: allow -->`.
- gha's `check-quarto-website` stops at its first failing step and GitHub shows at most 10 annotations per level;
  run the linters locally to see all.
- A PR that goes `dirty` gets no `pull_request` runs (gha#859); merge main into it.
- Read preview pages from the gh-pages branch with `gh api .../contents/pr-preview/pr-N/<path>?ref=gh-pages -H "Accept: application/vnd.github.raw"`.
- mcsg's push hook runs `check-term-links` on every div a PR touches.
  mcsg's numeric `.sol` answers read "The answer is N."
- dsc's PDF render needs `rsvg-convert` (apt `librsvg2-bin`) for SVG figures.

## PR driving notes

- mcsg's check-term-links fails older branches after a main merge;
  fix with gha's `check-term-links/link-terms.py` using each site's gh-pages `anchor-index.json`, then review its picks.
- mcsg#191 (term links over all exercises) finished in 13 batches (mcsg PRs 236-248), closed 2026-12-12.
  Senses used: DFA input(s) -> dsc def-state-machine;
  Racket function -> ifp def-program-function;
  quantifier "domain" -> mcs def-domain-of-discourse;
  recursive "base case" -> mcs def-recursive-algorithm;
  proof "argument" -> mcs def-logical-argument;
  "relation from A to B" -> dsc def-binary-relation.
- check-heading-siblings counts only numbered headings;
  labs use Before you start / Tasks / Wrapping up.
- check-merge-drops (fail: true in csci201) flags a merge that replaces one side's lines;
  rebuild the PR as one commit on a fresh branch.
- To update a stacked child after its parent squash-merged: `git merge --no-commit -s ours origin/main; git read-tree -u --reset origin/main; git diff <old base> <child head> | git apply --3way`, regenerate, commit.
- mcsg's `Check student copy` job takes about 45 min; the Claude review about 8.
- A Quarto listing with `sort: false` orders lab1, lab10, lab2; list `labs/lab?.qmd` then `labs/lab??.qmd`.
- mcsg student test in a cloud session: render a document from the render list (`quarto render ... --to gfm [--profile solution]`).

## Prose checks

- check-joined-clauses (gha PR 2420): flags a semicolon joining two statements;
  warn-only;
  allow `<!-- joined-ok: reason -->`.
  Callers in csci201, mcs, ifp, dsc, ccds.
- check-inline-examples (gha PR 2429): flags "for example" inside def/thm/rem divs;
  the example belongs in an `#exm-` div.
  Callers in all five sites.
- Offered, not done: a check for parenthetical definition links "(@def-x)".
  Ezra prefers terms linked inline.
- A new gha check script with several functions needs `# check-one-function-per-file: allow-multiple` on line 2.
- Check drift: sites made from qwt never get checks qwt adds later.
  term-links is missing from mcs, ifp and dsc.
  Proposed: add term-links to qwt plus a sync, and one catch-up PR per site.

## Pedagogy resources

- BETTER in STEM (NSF DUE-2111613, WWU/Whatcom CC/UTRGV), reviewed 2026-12-07: a framework of indicators, no math/CS content.
  Adopted (Ezra "daytb"): proof critique (Worksheet 4), exam wrappers (MT1, MT2), 3-3-3 final review, mid-quarter survey (week 5), in mcsg#142 and csci201#57.
  Not adopted: exam choice, class-wide redo rule, peer observation.
- Stanford CS103: "How to Succeed" adapted in original prose (csci201#65);
  materials are copyright Stanford, so never copy.
  Suggested, not done: incomplete/withdraw paragraph, practice exams, regrade and late-day policies.
- Topic-order comparison (2026-12-12): our order matches Rosen/Epp closely;
  the calendar lacks a functions lecture before big-O.
  Automata-before-trees differs from Rosen/Epp/Fleck.
  When a source host is blocked, propose it for the environment allowlist at once.

## Video resources

- Watch callouts (`::: {.videos}`) and Read callouts (`::: {.reading}`) via `filters/watch-callouts.lua` in mcs, dsc and ifp.
  Each Watch callout is its own `_<stem>_videos.qmd` subfile, included after the div it explains.
  Cite with `[-@key]`.
- Ezra (2026-12-13): Read callouts split into "Another take" (same level) and "Going further" (beyond 201).
- Linked series: Trefor Bazett "Discrete Math (Full Course)" PLHXZ9OQGMqxersk8fUxiUMSIx0DBqsKZS;
  Luvreet Sangha SCU Math 51 2024 PLShth7hrtLHOsT1pv0cvxP00rq1m6vETw;
  MIT 6.042J Fall 2010 PLB7540DEDD482705B.
- Linked selectively (2027-01-01): TrevTutor, playlists PLDDGPdw7e6Ag1EIznZ-m-qXu4XX3A0cIz (sets to functions),
  PLDDGPdw7e6Aj0amDsYInT_8p6xTSTGEi2 (counting to graphs),
  and PLDDGPdw7e6Aj1mcWm3pcUo41PbmpbaRZD (theory of computation).
  Link one only where a page has no video.
  Linked so far on mcs divisibility: uBI6ZHyFq_Y and d-n92Ml1iu0.
  Linked so far on dsc coloring and planar graphs: J7g5HMZgKMU, miAyelTI5sQ, and ETtXKpfBWNI.
  Candidates for pages with no video, not reviewed because their captions could not be fetched:
  tree traversals (z_OwSnFY_5s), DFAs (zF3RjLpYMUE, njzrUYrCK0w), formal languages (7MBpk4gJRkk),
  and inverse functions (1cvQhfZGF7Q).
  Read a video's transcript before linking it.
- Second tier (not linked): SawFin Mathematics PLl-gb0E4MII28GykmtuBXNUNoej-vY5Rz;
  NPTEL PL0862D1A947252D20 (has finite automata);
  Neso Academy PLBlnK6fEyqRhqJPDXcvYlLfXPh37L89g3.
- Skip: freeCodeCamp G9JxuWk7BDA;
  NPTEL PLbMVogVj5nJQ-tIzyygzzLLxomzlbIiE4 and PLwdnzlV3ogoVxVxCTlI45pDVM1aoYoMHf;
  Randy Davila;
  MathIsGreatFun.
- Ezra (2026-12-14): don't link the PLH72EKtvoHuZzmCaZuEXrJi0zSU0U2oVk playlist (unofficial re-upload) or rosikand/notes (no license).

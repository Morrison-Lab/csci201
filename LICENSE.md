# License

Our own work in this repository is under two licenses: one for the words and pictures, and one for the code.

| What | License |
| --- | --- |
| The course content: prose, tables and figures in `chapters/`, `images/` and `index.qmd`, as they appear on the rendered site | [Creative Commons Attribution-ShareAlike 4.0 International](https://creativecommons.org/licenses/by-sa/4.0/) (CC BY-SA 4.0; [legal code](https://creativecommons.org/licenses/by-sa/4.0/legalcode)) |
| Code: the R package in `R/`, the figure script in `images/`, the Lua filters, the stylesheets and page includes, the workflow and helper scripts | MIT License, in [`LICENSE`](LICENSE) |

The course content was under CC BY 4.0 until 2026-12-17, when it moved to CC BY-SA 4.0,
so that material adapted from CC BY-SA works can join it under one license.
Copies taken before that date keep CC BY 4.0.

Neither license covers the following, since they are not ours to license:

- **Quotations and cited material** belong to their authors.
- **Adapted items under another license**, such as an exercise adapted from a CC BY-NC-SA book,
  carry that license in the collapsed Source callout at the end of each adapted item,
  and that license, not this one, covers them.
- **The `latex-macros/` submodule** carries its own license.
- **Vendored extensions** in `_extensions/` carry their own licenses where they include one.
  `coatless-quarto/custom-callout` is not in this repository:
  `tools/install-extensions.py` fetches it when the site renders.
  It is under the GNU Affero General Public License 3.0, in [its repository](https://github.com/coatless-quarto/custom-callout).
- **Quarto's own page scripts, styles and fonts** in the rendered site carry their own licenses.

When reusing the course content, credit "CSCI 201 course logistics, Morrison-Lab/csci201" with a link to <https://github.com/Morrison-Lab/csci201>, link the license, and say what you changed.

The plain-text `LICENSE` file holds only the MIT License, because the R package names it (`License: MIT + file LICENSE` in `DESCRIPTION`).

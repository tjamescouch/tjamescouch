# profile-showcase

presents the visual gallery and concise repository index on `github.com/tjamescouch`.

## state

- introduction to `sel` with a two-line example, the same formula in rendered TeX directly above it so that a reader can learn `sel` by comparing them, install command, and links to the tour and cheat sheet
- picture grid, two columns wide with every row full (`assets/*.png`, `assets/*.jpg`), before the project lists; eight panels now: `sel2rtl` / `owaveform`, `sel2metal`, `ospice`, `owavefront`, `omolecule`, `babytalk`, `oleaner`, `strataweave`
- *More projects* list covering every other featured repository in one line each, grouped as tools, simulations and worlds, language models, and other experiments
- the set of featured repositories: every public repository with a live GitHub Pages site, in at least one line, and any others the author picks; which of them get a panel is the author's pick

## capabilities

- link every featured repository by name to its source and, if it has a GitHub Pages site, to that live page as well
- link each panel's picture to the live page, or to the repository if there is none (`sel2metal` and `oleaner` link to their repositories); a panel that shows two projects opens the one that runs in the browser
- caption each panel in at most three sentences: what it does, then what it is tested against if anything
- describe each project with understated, verifiable technical scope and an explicit `*(experimental)*` label after the name of every unproven prototype [partial: `orobotics` is called "a prototype" in its line but carries no label]

## invariants

- every image path in `README.md` resolves to an existing checked-in file under `assets/`, and every image has alt text saying what it shows
- a picture stays in `assets/` when the grid stops showing it
- every project link and live page answers `200` without a sign-in [partial: all do today, but nothing checks it]
- `README.md` stays visually led with zero walls of text and zero unverified claims: a number or a "tested against" in it can be found in the linked repository

# profile-showcase

presents the visual gallery and concise repository index on `github.com/tjamescouch`.

## state

- introduction to `sel` with a two-line example, install command, and links to the tour and cheat sheet
- picture grid, two columns wide with every row full (`assets/*.png`, `assets/*.jpg`), before the project lists; six panels now: `sel2rtl` / `owaveform`, `sel2metal`, `ospice`, `owavefront`, `omolecule`, `babytalk`
- *More projects* list covering every other featured repository in one line each, grouped as tools, simulations and worlds, language models, and other experiments
- the set of featured repositories [unclear: what earns a repository a place, and a panel over a line? `babys-first-tensors` has a live page and appears nowhere]

## capabilities

- link every featured repository by name to its source and, if it has a GitHub Pages site, to that live page as well
- link each panel's picture to the live page, or to the repository if there is none (`sel2metal` is the only such panel); a panel that shows two projects opens the one that runs in the browser
- caption each panel in at most three sentences: what it does, then what it is tested against if anything
- describe each project with understated, verifiable technical scope and an explicit `*(experimental)*` label after the name of every unproven prototype [partial: `orobotics` is called "a prototype" in its line but carries no label]

## invariants

- every image path in `README.md` resolves to an existing checked-in file under `assets/`, and every image has alt text saying what it shows
- every file under `assets/` is shown in `README.md` [unclear: keep or delete the `11` of `17` that the grid no longer shows?]
- every project link and live page answers `200` without a sign-in [partial: all do today, but nothing checks it]
- `README.md` stays visually led with zero walls of text and zero unverified claims: a number or a "tested against" in it can be found in the linked repository

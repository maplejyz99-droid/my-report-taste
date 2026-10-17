# NJU Beamer extension: publication verification

Verified on 2026-10-17 using macOS ARM64, Python 3.13 and the existing Homebrew Tectonic 0.16.9 installation. This documents a local publication check, not a cross-platform or real-presentation evaluation.

## Published content

- GRD-011 contains the editable two-slide starter and the eight-slide research extension, with seven reusable body-page sources.
- All published template code and slide sources are byte-identical to the previously collected extension; its usage guide was made portable.
- The upstream theme is pinned to `00d78fd5c404912eebccb0d586b4771df9e19d93`. Preparation was actually run over the network, downloading and verifying the four institutional images by SHA-256.
- Brand images, compiled PDFs containing those images, private preference records, fonts and raw machine-specific logs are not distributed. Installing the skill does not trigger a download.

## Checks performed

- `library.py validate --strict`: 36 entries, 12 routes, 35 gates, 22 assets; zero warnings.
- Skill unittest suite: 76 tests passed, including destination preservation, hash mismatch rejection, bounded remote reads and offline preparation.
- Repository unittest suite: 31 tests passed, including installation and repeatable release packaging.
- Public distribution check: required files, relative Markdown links and bounded privacy-pattern checks passed.
- Searches for `南大模板`, `NJU Beamer` and `南大 Beamer 科研汇报` retrieve GRD-011.
- Explicit progress + GRD-011 selection preserves the provided template and loads its four acceptance gates.
- The newly prepared project was compiled with `python3 build.py --offline` and `python3 build.py main.tex --offline`: eight and two pages respectively.
- Both PDFs embed their fonts with Unicode mapping; Chinese text is extractable and the extracted text matches the collected version.
- Every page was rendered with Poppler at a maximum dimension of 1280 px. All ten pages are pixel-identical to the corresponding collected PDFs rendered with the same command.
- Final TeX logs contain no compilation errors, missing characters, overfull boxes or underfull boxes.
- Changed-file whitespace checking passes except for one pre-existing trailing space in the verbatim upstream `nju.sty` (line 84). That file is intentionally preserved byte-for-byte and was checked by content identity instead.

Tectonic initially failed while initializing macOS system configuration in the restricted execution sandbox. No compiler/helper processes remained; the same bounded, offline commands succeeded outside that sandbox. No extra TeX distribution was installed. Font-path portability warnings remain expected when the build uses installed system fonts.

## Limits

The mathematical examples and synthetic measurements are teaching material. Windows, XeLaTeX, Overleaf, uncached first-time TeX dependency downloads and projection readability were not tested in this publication check. Future reports must replace placeholders and recheck all pages after changing content or fonts. The release scanner is a bounded check, not legal clearance or a comprehensive security audit.

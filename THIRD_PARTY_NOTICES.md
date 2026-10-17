# Attribution and distribution boundaries

The repository LICENSE covers this project's own scripts, documentation, derived design analysis, and original synthetic examples. It does not grant rights to external source documents, names, trademarks, brands, figures, photographs, fonts, or linked websites.

The reference catalog preserves public source links where available. Text cards describe abstract layout/narrative principles; source slides, reports, screenshots, videos, logos and font binaries are not distributed. A card's source-license field describes the external source, not a replacement license for it. Unknown source permission remains unknown.

Some references originated in a private collection. Private feedback, local source filenames, source files and quantitative inspection logs were excluded. A design card is not evidence that its source was independently revalidated for this release, nor that the source author endorses this project.

Optional fonts mentioned in the documentation include Adobe Source Han Sans, Source Han Serif, and Source Sans 3. Obtain them directly from their official repositories and preserve their SIL Open Font License notices if redistributing them:

- https://github.com/adobe-fonts/source-han-sans
- https://github.com/adobe-fonts/source-han-serif
- https://github.com/adobe-fonts/source-sans

No font download occurs during installation. No Microsoft font is bundled.

The synthetic demonstration is original fixture data and presentation material created for this repository. It contains no measurements from a real research project. Core Python helpers use the Python standard library; Pillow and external rendering tools are optional dependencies under their own licenses and are not vendored here.

The style gallery contains original editable pages and their rendered PNG previews using that same synthetic fixture. It includes no screenshots from the external reference decks. The gallery's Arial and Courier New font names are layout choices, not redistributed font binaries. Its optional builder requires a host-provided `@oai/artifact-tool`; neither that package nor its license is supplied by this repository.

If you add an asset, document its exact source, license and allowed redistribution before including it. An asset being publicly viewable or supplied in a chat does not itself establish redistribution rights.

## NJU SME Beamer source template (GRD-011)

The source code in `skills/my-report-taste/assets/GRD-011/nju-sme-beamer/` derives from https://github.com/qby1210/nju_sme_beamer at commit `00d78fd5c404912eebccb0d586b4771df9e19d93`. Its original MIT LICENSE and THIRD_PARTY.md are preserved alongside it. Copyright (c) 2023 EagleBear; Copyright (c) 2026 nju_sme_beamer contributors. The eight-slide research extension was authored with Codex on this theme; the upstream starter contains two slides.

Institutional images and PDFs containing those marks are not distributed here. Only an explicit run of the preparation helper obtains four image files from that pinned upstream commit and verifies their SHA-256 digests. An existing upstream directory may be used offline with the same verification. School names and marks remain with their respective owners; the code license does not grant additional trademark rights or imply institutional endorsement. No font files or private build logs are included. Demonstration data is synthetic and must not be presented as measured research results.

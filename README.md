# The Enchan Field

**An Effective Field Framework for Geometric Stabilization and Non-Linear Relaxation**

Mitsuhiro Kobayashi · [ORCID](https://orcid.org/0009-0008-0355-2704)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20121394.svg)](https://doi.org/10.5281/zenodo.20121394)

The public repository for the paper, its LaTeX sources, figures, publication archives and provenance records. First published 11 May 2026. The current published version is **v1.1 (14 December 2026)**, a mathematical and interpretive clarification of v1.0.5.

## Read the paper

| Current release — v1.1 | Resource |
| --- | --- |
| Paper | [Published PDF](./zenodo_bundle/v1.1/The-Enchan-Field-Paper-v1.1.pdf) |
| Citation and publication record | [Zenodo — Concept DOI](https://doi.org/10.5281/zenodo.20121394) |
| Source | [LaTeX manuscript](./main.tex) · [published source ZIP](./zenodo_bundle/v1.1/The-Enchan-Field-Paper-v1.1.zip) |
| Changes | [Release notes](./RELEASE_NOTES_v1.1.md) · [Changelog](./CHANGELOG.md) |
| Verification | [Publication archive](./zenodo_bundle/v1.1) · [SHA-256 manifest](./zenodo_bundle/v1.1/MANIFEST_SHA256.txt) |

The root manuscript and PDF correspond to v1.1. The versioned archive preserves the published files; later repository maintenance does not constitute a new paper version.

## Abstract

The Enchan Field is proposed as an effective field framework for describing geometric stabilization across continuous and discrete systems. Its starting point is the possibility that gravity-like stabilization phenomena are not governed solely by material source terms, but also by the relaxation structure of geometry itself. In this view, coherent large-scale structures arise from a field medium whose response becomes non-linear when deformation, concentration, or interaction intensity exceeds a characteristic scale.

The paper introduces a geometric order field $S(x)$ and an effective relaxation equation, interpreting the non-linear screening response as finite field tension. It also examines a computational analogue in discrete graph dynamics, in which high-degree hubs can produce excessive local influence. The reported numerical examples motivate this connection; they do not establish a universal convergence theorem or an exact identity between continuous-field and graph dynamics.

## What's new in v1.1

The astrophysical interpretation now distinguishes three quantities that need not coincide:

- The quadratic gradient contribution to field energy, which scales as $r^{-2}$ for a logarithmic profile in the weak-gradient regime.
- The total field energy, which also depends on the potential and other contributions. A local example demonstrates that the potential term can cancel the quadratic gradient term.
- The equivalent dynamical density inferred from the acceleration, which is a downstream Newtonian interpretation rather than the actual field energy density divided by $c^2$.

Using the weak-field geometric readout $\boldsymbol{g}=c^2\nabla S$, an inward logarithmic profile still gives an approximately constant circular speed on a finite radial interval. The field equation, numerical demonstrations and figures are unchanged. The revision does not assert a globally asymptotically flat logarithmic solution or an unconditional stability theorem.

See the [v1.1 release notes](./RELEASE_NOTES_v1.1.md) for the full scope.

## Publication history

| Version | Manuscript date | Summary | Files |
| --- | --- | --- | --- |
| **v1.1** | 14 Dec 2026 | Astrophysical interpretation and density distinction | [PDF and source](./zenodo_bundle/v1.1) |
| v1.0.5 | 19 Nov 2026 | Variational normalization and claim boundaries | [Zenodo archive](./zenodo_bundle/v1.0.5) · [release notes](./RELEASE_NOTES_v1.0.5.md) |
| v1.0.4 and earlier | From 11 May 2026 | Earlier formulations and repository releases | [Zenodo version history](https://doi.org/10.5281/zenodo.20121394) · [GitHub release history](https://github.com/EnchanTheory/The-Enchan-Field-Paper/releases) |

Zenodo is the authoritative publication record. The existing GitHub Releases are historical repository snapshots; they are not a separate source of truth for the latest published manuscript.

## Repository structure

```text
main.tex                     Current published manuscript (v1.1)
main.pdf                     Current published PDF (v1.1)
figures/                     Figures used by the manuscript
source_v1.0.5/               Standalone historical LaTeX source
source_v1.1/                 Standalone v1.1 LaTeX source
zenodo_bundle/
  v1.0.5/                    Exact archived publication PDF and ZIP
  v1.1/                      Exact archived publication PDF and ZIP
  README.md                  Archive guide and legacy-file explanation
CHANGELOG.md                 Revision history
RELEASE_NOTES_v1.1.md        Current revision details
DATA_PROVENANCE.md           Dataset retrieval and checksums
FIGURE_PROVENANCE.md         Figure provenance and checksums
CITATION.cff                 Citation metadata
LICENSE                      Research and verification license
```

## Build and verify

The manuscript uses LaTeX with `latexmk` and a TeX distribution providing the packages listed in `main.tex` (e.g. TeX Live). From the repository root:

```sh
mkdir -p build/latex
latexmk -pdf -file-line-error -halt-on-error -interaction=nonstopmode -outdir=build/latex main.tex
python3 .github/scripts/build_zenodo_bundle.py
```

The generated PDF and candidate distribution go into `build/`, not the published archive. To verify archived PDF/ZIP checksums, extracted sources and the current root publication without compiling:

```sh
python3 .github/scripts/build_zenodo_bundle.py --verify
```

The [manual GitHub Actions workflow](./.github/workflows/compile_latex.yml) also builds candidate artifacts without writing to the repository or publishing a release. Build output can differ at the binary level because of the TeX environment and PDF metadata; cite or download the preserved published PDF for the exact version.

For benchmark provenance, consult [data provenance](./DATA_PROVENANCE.md) and [figure provenance](./FIGURE_PROVENANCE.md). Raw third-party datasets and the proprietary solver core are not included. Manuscript compilation is distinct from reproducing the reported computational experiments.

## Citation

Kobayashi, M. (2026). *The Enchan Field: An Effective Field Framework for Geometric Stabilization and Non-Linear Relaxation*. Zenodo. https://doi.org/10.5281/zenodo.20121394

```bibtex
@misc{kobayashi2026enchanfield,
  author    = {Kobayashi, Mitsuhiro},
  title     = {The Enchan Field: An Effective Field Framework for Geometric Stabilization and Non-Linear Relaxation},
  year      = {2026},
  publisher = {Zenodo},
  doi       = {10.5281/zenodo.20121394},
  url       = {https://doi.org/10.5281/zenodo.20121394}
}
```

Use the Concept DOI for the work across versions. For an exact historical citation, select the corresponding version-specific DOI in Zenodo.

## Related resources

- [Enchan Field Notes](https://github.com/EnchanTheory/Enchan-Field-Notes) — precursor notes.
- [Enchan Cosmic / Enchan Web OS](https://github.com/EnchanTheory/Enchan-Web-OS) — related computational implementation.

## License

The materials are available under the [Enchan Research & Verification License v1.0](./LICENSE). Public access does not grant unrestricted reuse, commercial use, redistribution of derivatives or patent rights. Refer to the full license for its terms.

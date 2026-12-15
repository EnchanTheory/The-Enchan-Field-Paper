# Publication archives

The versioned folders contain the exact previously deposited PDF and source ZIP, together with a repository-generated SHA-256 manifest. The [Concept DOI](https://doi.org/10.5281/zenodo.20121394) is the canonical citation across versions.

| Version | Archived files |
| --- | --- |
| **v1.1** | [PDF, ZIP and manifest](./v1.1) — current published version |
| v1.0.5 | [PDF, ZIP and manifest](./v1.0.5) — historical Zenodo distribution |

The older unversioned files in this directory are retained for compatibility with historical GitHub links. They are historical GitHub build outputs, not the authoritative current publication. In particular, the flat v1.0.5 PDF and the versioned Zenodo v1.0.5 PDF are distinct binary artifacts. Use the versioned archive for exact publication bytes.

Do not regenerate, replace or delete a published version's PDF or ZIP when building the manuscript. Candidate builds belong under `build/`. Verify the archives and root publication from the repository root with:

```sh
python3 .github/scripts/build_zenodo_bundle.py --verify
```

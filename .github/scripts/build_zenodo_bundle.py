#!/usr/bin/env python3
"""Verify frozen publication files or build a separate, unpublished candidate.

Never writes to zenodo_bundle/, source_v*/ or the published root PDF.
"""
from __future__ import annotations

import argparse
import hashlib
import re
import shutil
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ARCHIVES = ROOT / "zenodo_bundle"
BUILD = ROOT / "build"
STEM = "The-Enchan-Field-Paper-v"
FIGURE_HASHES = {
    "figures/enchan_ising_tabu_comparison.png": "a0f6226b03a7bb5add9cad4fd47ec2dc13728d3094dc6f41e54b15bbd0c72b19",
    "figures/enchan_solar_system_delta_accel_boost.png": "60f180f74471036404472f2730b1055451e747813285b658422e8155bb1f8959",
    "figures/enchan_solar_system_delta_accel_delta_g.png": "603043042857047fab1f2ae4c20400fb04010ab971a131167a091496f9db37c5",
    "figures/enchan_web_google_audit.png": "002529c4926244a4b714550023aa25b4c02d10e8a8d877bf7c9fab9f1ae1be10",
}
SHARED = ["LICENSE", "DATA_PROVENANCE.md", "FIGURE_PROVENANCE.md", *FIGURE_HASHES]


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def require(condition: bool, message: str) -> None:
    if not condition:
        raise SystemExit(message)


def read_version(path: Path) -> str:
    source = path.read_text(encoding="utf-8")
    match = re.search(r"\\date\{[^\r\n]*?\b(?:v|Version\s+)(\d+\.\d+(?:\.\d+)?)\b", source)
    require(match is not None, f"Cannot determine manuscript version: {path}")
    return match.group(1)


def write_manifest(directory: Path, names: list[str]) -> None:
    (directory / "MANIFEST_SHA256.txt").write_text(
        "".join(f"{digest((directory / name).read_bytes())}  {name}\n" for name in names),
        encoding="utf-8",
    )


def verify_archives() -> None:
    directories = sorted(path for path in ARCHIVES.glob("v*") if path.is_dir())
    require(bool(directories), "No versioned publication archives found")
    for directory in directories:
        version = directory.name[1:]
        pdf = f"{STEM}{version}.pdf"
        archive = f"{STEM}{version}.zip"
        manifest = directory / "MANIFEST_SHA256.txt"
        expected = {}
        for line in manifest.read_text(encoding="utf-8").splitlines():
            value, name = line.split(None, 1)
            expected[name] = value
        require(set(expected) == {pdf, archive}, f"Unexpected manifest entries: {directory}")
        for name, value in expected.items():
            require(digest((directory / name).read_bytes()) == value, f"Archive hash mismatch: {directory / name}")
        snapshot = ROOT / f"source_v{version}"
        require(read_version(snapshot / "main.tex") == version, f"Snapshot version mismatch: {snapshot}")
        with zipfile.ZipFile(directory / archive) as z:
            require(z.testzip() is None, f"Invalid ZIP: {directory / archive}")
            for name in ["main.tex", *SHARED]:
                require(z.read(name) == (snapshot / name).read_bytes(), f"Snapshot differs from publication: {snapshot / name}")
            # The original package README is historical; the browsing guide may be refreshed.
            if "REVISION_v1.0.5.md" in z.namelist():
                require(z.read("REVISION_v1.0.5.md") == (snapshot / "REVISION_v1.0.5.md").read_bytes(),
                        f"Inherited revision record differs: {snapshot}")
        print(f"OK: frozen publication v{version}, hashes and extracted source")


def verify_current() -> None:
    version = read_version(ROOT / "main.tex")
    directory = ARCHIVES / f"v{version}"
    snapshot = ROOT / f"source_v{version}"
    for name in ["main.tex", *SHARED]:
        require((ROOT / name).read_bytes() == (snapshot / name).read_bytes(), f"Root source mismatch: {name}")
    require((ROOT / "main.pdf").read_bytes() == (directory / f"{STEM}{version}.pdf").read_bytes(),
            "Root main.pdf differs from the published PDF")
    print(f"OK: root source and PDF match published v{version}")


def build_candidate(pdf: Path) -> None:
    version = read_version(ROOT / "main.tex")
    pdf_bytes = pdf.read_bytes()
    require(pdf_bytes.startswith(b"%PDF-") and b"%%EOF" in pdf_bytes[-2048:], f"Invalid PDF: {pdf}")
    for name, expected in FIGURE_HASHES.items():
        require(digest((ROOT / name).read_bytes()) == expected, f"Figure hash mismatch: {name}")
    names = ["main.tex", "README.md", "CHANGELOG.md", "CITATION.cff",
             f"RELEASE_NOTES_v{version}.md", *SHARED]
    for name in names:
        require((ROOT / name).is_file(), f"Missing source package file: {name}")
    output = BUILD / f"v{version}"
    output.mkdir(parents=True, exist_ok=True)
    pdf_name = f"{STEM}{version}.pdf"
    zip_name = f"{STEM}{version}.zip"
    shutil.copyfile(pdf, output / pdf_name)
    with zipfile.ZipFile(output / zip_name, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for name in names:
            info = zipfile.ZipInfo(name, date_time=(1980, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o100644 << 16
            z.writestr(info, (ROOT / name).read_bytes(), compresslevel=9)
    with zipfile.ZipFile(output / zip_name) as z:
        require(z.testzip() is None and z.namelist() == names, "Candidate ZIP integrity check failed")
        require(z.read("main.tex") == (ROOT / "main.tex").read_bytes(), "Candidate source differs")
    write_manifest(output, [pdf_name, zip_name])
    print(f"OK: unpublished build candidate v{version} in {output}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--verify", action="store_true", help="Check frozen archives and root publication; do not build")
    parser.add_argument("--pdf", type=Path, default=BUILD / "latex" / "main.pdf",
                        help="Newly compiled candidate PDF (default: build/latex/main.pdf)")
    args = parser.parse_args()
    verify_archives()
    if args.verify:
        verify_current()
    else:
        build_candidate(args.pdf)


if __name__ == "__main__":
    main()

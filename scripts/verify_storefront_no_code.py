"""Guardrail ensuring the Public Storefront (`agency-mbs`) has ZERO code/data/PDF leaks
and passes HTML, JSON-LD, XML sitemap, BOM, and asset-link integrity checks.
"""

from __future__ import annotations

import json
import pathlib
import re
import sys
import xml.etree.ElementTree as ET

REPO_ROOT = pathlib.Path(__file__).resolve().parents[1]
SELF_REL = pathlib.Path("scripts") / "verify_storefront_no_code.py"

FORBIDDEN_EXTS = {
    ".py", ".ipynb", ".csv", ".parquet", ".pkl", ".npz", ".npy",
    ".mmap", ".onnx", ".pt", ".h5", ".joblib", ".pdf", ".db",
    ".sqlite", ".xlsx", ".typ",
}

FORBIDDEN_PATTERNS = [
    # Legacy v1.1.0 internal codenames & market-vendor tokens
    r"\bPrism_Prepayment_Engine\b",
    r"\bprism_pricing_service\b",
    r"\bvPools\b",
    r"\bVichara\b",
    r"\bProSupp\b",
    r"\bS490\b",
    r"\beMBS\b",
    r"\bcore_tfl_numpy_runtime\b",
    r"\bcore_aad_and_batch_engine\b",
    r"\bGenericCalibratedEngine\b",
    r"\bShared PV Risk Cube",
    r"\bS-curve spine",
    r"\bAAD kernel",
    r"\.mmap\b",
    r"\bremic_deal_v1\b",
    r"\bantigravity\b",
    r"C:\\Users\\",
    r"/Users/Don",
    # axiomPRISM 2.0.0 / MSR v2.3 internal modules, artifacts & workstation tokens
    r"\bphysical_kernel\b",
    r"\bremic_ast_numba\b",
    r"\bfisher_gp_allocator\b",
    r"\bloan_level_quadrature\b",
    r"\bmsr_tab2_analytics\b",
    r"\bmsr_acquisition_proforma\b",
    r"\bsabr_skew_engine\b",
    r"\bcaplet_stripper\b",
    r"\bql_plumbing\b",
    r"\bird_pricer\b",
    r"\bEris_20261208\b",
    r"\bVolSpreadsFXMarks\b",
    r"\bv200_[a-z0-9_]+\b",
    r"\bAgencyMBS_Studio\b",
    r"\bglobal_config\.json\b",
    r"\bdesk4_booked_hedges\b",
    r"\bstage_02d_\w+\b",
    r"localhost:85\d\d",
    r"127\.0\.0\.1:85\d\d",
]

IMAGE_EXTS = {".png", ".jpg", ".jpeg", ".svg", ".ico"}


def verify_static_portal() -> list[str]:
    errors: list[str] = []

    index_path = REPO_ROOT / "docs" / "index.html"
    not_found_path = REPO_ROOT / "docs" / "404.html"
    robots_path = REPO_ROOT / "docs" / "robots.txt"
    sitemap_path = REPO_ROOT / "docs" / "sitemap.xml"

    for req in (index_path, not_found_path, robots_path, sitemap_path):
        if not req.exists():
            errors.append(f"Missing required portal file: {req.relative_to(REPO_ROOT)}")

    if errors:
        return errors

    html = index_path.read_text(encoding="utf-8")

    if 'name="google-site-verification"' not in html:
        errors.append("docs/index.html missing google-site-verification meta tag")
    if 'rel="canonical" href="https://dkayum62.github.io/agency-mbs/"' not in html:
        errors.append("docs/index.html missing canonical URL link tag")
    if 'property="og:image"' not in html:
        errors.append("docs/index.html missing og:image meta tag")

    ld_blocks = re.findall(
        r'<script\s+type="application/ld\+json">(.*?)</script>', html, re.DOTALL | re.IGNORECASE
    )
    if not ld_blocks:
        errors.append("docs/index.html missing application/ld+json structured data")
    for idx, block in enumerate(ld_blocks, start=1):
        try:
            json.loads(block)
        except json.JSONDecodeError as exc:
            errors.append(f"Invalid JSON-LD block #{idx} in docs/index.html: {exc}")

    try:
        tree = ET.parse(sitemap_path)
        root = tree.getroot()
        locs = [el.text.strip() for el in root.iter() if el.tag.endswith("loc") and el.text]
        if "https://dkayum62.github.io/agency-mbs/" not in locs:
            errors.append("docs/sitemap.xml missing canonical portal URL")
    except ET.ParseError as exc:
        errors.append(f"Invalid XML in docs/sitemap.xml: {exc}")

    # Verify every local assets/* image referenced in HTML or Markdown exists on disk
    check_docs = [
        index_path,
        not_found_path,
        REPO_ROOT / "README.md",
        REPO_ROOT / "PRISM_PLATFORM.md",
    ]
    for doc in check_docs:
        if not doc.exists():
            continue
        txt = doc.read_text(encoding="utf-8")
        for ref in re.findall(r'(?:src|href)=["\'](assets/[^"\']+)["\']', txt):
            if not (REPO_ROOT / ref).exists():
                errors.append(f"Broken local asset reference `{ref}` in {doc.relative_to(REPO_ROOT)}")

    return errors


def main() -> int:
    files = [
        p for p in REPO_ROOT.rglob("*")
        if p.is_file() and ".git" not in p.parts and "__pycache__" not in p.parts and "_site" not in p.parts
    ]

    bad_files = [
        str(p.relative_to(REPO_ROOT))
        for p in files
        if p.relative_to(REPO_ROOT) != SELF_REL and p.suffix.lower() in FORBIDDEN_EXTS
    ]
    if bad_files:
        print(f"[FAIL] Code, notebook, PDF, or dataset file found in public storefront: {bad_files}", file=sys.stderr)
        return 1

    tok_hits: list[tuple[str, str]] = []
    bom_hits: list[str] = []
    for p in files:
        if p.suffix.lower() in IMAGE_EXTS:
            continue
        raw = p.read_bytes()
        if raw.startswith(b"\xef\xbb\xbf"):
            bom_hits.append(str(p.relative_to(REPO_ROOT)))
        if p.relative_to(REPO_ROOT) == SELF_REL:
            continue
        txt = raw.decode("utf-8")
        for pat in FORBIDDEN_PATTERNS:
            if re.search(pat, txt, re.IGNORECASE):
                tok_hits.append((str(p.relative_to(REPO_ROOT)), pat))

    if bom_hits:
        print(f"[FAIL] UTF-8 BOM detected in storefront files: {bom_hits}", file=sys.stderr)
        return 1

    if tok_hits:
        print(f"[FAIL] Forbidden internal token found in public storefront: {tok_hits}", file=sys.stderr)
        return 1

    portal_errs = verify_static_portal()
    if portal_errs:
        for err in portal_errs:
            print(f"[FAIL] {err}", file=sys.stderr)
        return 1

    pngs = sorted((REPO_ROOT / "assets").glob("*.png"))
    if len(pngs) < 6:
        print(f"[FAIL] Expected >= 6 showcase PNGs in assets/, found {len(pngs)}", file=sys.stderr)
        return 1

    print(
        f"[PASS] Public Storefront OK: {len(files)} files | 0 notebooks/code/datasets/PDFs | "
        f"{len(pngs)} visual assets | 0 BOMs | valid HTML/JSON-LD/sitemap | 0 proprietary leaks."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

"""Guardrail ensuring the Public Storefront (`agency-mbs`) contains ZERO code/notebooks/data."""

from __future__ import annotations

import pathlib
import re
import sys

REPO_ROOT = pathlib.Path(__file__).resolve().parents[1]
SELF_REL = pathlib.Path("scripts") / "verify_storefront_no_code.py"

FORBIDDEN_EXTS = {
    ".py", ".ipynb", ".csv", ".parquet", ".pkl", ".npz", ".npy",
    ".mmap", ".onnx", ".pt", ".h5", ".joblib", ".pdf", ".db",
}

FORBIDDEN_PATTERNS = [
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
]


def main() -> int:
    files = [
        p for p in REPO_ROOT.rglob("*")
        if p.is_file() and ".git" not in p.parts and "__pycache__" not in p.parts
    ]

    bad_files = [
        str(p.relative_to(REPO_ROOT))
        for p in files
        if p.relative_to(REPO_ROOT) != SELF_REL and p.suffix.lower() in FORBIDDEN_EXTS
    ]
    if bad_files:
        print(f"[FAIL] Code, notebook, or dataset file found in public storefront: {bad_files}", file=sys.stderr)
        return 1

    tok_hits = []
    for p in files:
        if p.relative_to(REPO_ROOT) == SELF_REL or p.suffix.lower() in {".png", ".jpg", ".jpeg", ".svg", ".ico"}:
            continue
        txt = p.read_text(encoding="utf-8")
        for pat in FORBIDDEN_PATTERNS:
            if re.search(pat, txt, re.IGNORECASE):
                tok_hits.append((str(p.relative_to(REPO_ROOT)), pat))

    if tok_hits:
        print(f"[FAIL] Forbidden internal token found in public storefront: {tok_hits}", file=sys.stderr)
        return 1

    pngs = sorted((REPO_ROOT / "assets").glob("*.png"))
    if len(pngs) < 5:
        print(f"[FAIL] Expected 5 showcase PNGs in assets/, found {len(pngs)}", file=sys.stderr)
        return 1

    print(
        f"[PASS] Public Storefront OK: {len(files)} files | 0 notebooks/code/datasets | "
        f"{len(pngs)} visual assets | 0 proprietary leaks."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""
One-click builder:
- Generates risk heat map from grc/risk_register.csv -> grc/artifacts/risk_heatmap.png
- Converts one-pager markdowns to PDFs using pandoc (if available) or pypandoc.
Folders scanned for one-pagers:
  grc/docs (GRC_OnePager.md)
  grc/iam (IAM_OnePager.md)
  grc/dataprotection (DataProtection_OnePager.md)
  grc/ir (IR_OnePager.md)
"""
import os, shutil, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
TOOLS = ROOT / "tools"
GRC = ROOT / "grc"
ART = GRC / "artifacts"

ONEPAGERS = [
    (ROOT / "grc" / "docs" / "GRC_OnePager.md", ROOT / "GRC_OnePager.pdf"),
    (ROOT / "grc" / "iam" / "IAM_OnePager.md", ROOT / "IAM_OnePager.pdf"),
    (ROOT / "grc" / "dataprotection" / "DataProtection_OnePager.md", ROOT / "DataProtection_OnePager.pdf"),
    (ROOT / "grc" / "ir" / "IR_OnePager.md", ROOT / "IR_OnePager.pdf"),
]

def run(cmd):
    print("+", " ".join(cmd))
    res = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    print(res.stdout)
    if res.returncode != 0:
        print(f"[WARN] Command failed (rc={res.returncode}): {' '.join(cmd)}")
    return res.returncode == 0

def have_exe(name):
    from shutil import which
    return which(name) is not None

def build_heatmap():
    in_csv = GRC / "risk_register.csv"
    out_png = ART / "risk_heatmap.png"
    ART.mkdir(parents=True, exist_ok=True)
    if not in_csv.exists():
        print(f"[SKIP] {in_csv} not found")
        return
    run([sys.executable, str(TOOLS / "make_risk_heatmap.py"), str(in_csv), str(out_png)])

def md_to_pdf(md_path: Path, out_pdf: Path):
    out_pdf.unlink(missing_ok=True)
    # Prefer pandoc CLI for best results
    if have_exe("pandoc"):
        cmd = ["pandoc", str(md_path), "-o", str(out_pdf), "--from", "markdown", "--pdf-engine=tectonic"]
        ok = run(cmd)
        if ok and out_pdf.exists():
            print(f"[OK] wrote {out_pdf}")
            return True

    # Fallback: pypandoc (requires pandoc installed underneath or it will download a copy)
    try:
        import pypandoc
        pypandoc.convert_file(str(md_path), "pdf", outputfile=str(out_pdf))
        print(f"[OK] wrote {out_pdf}")
        return True
    except Exception as e:
        print(f"[ERROR] Could not render {md_path} -> {out_pdf}: {e}")
        return False

def build_onepagers():
    for md, pdf in ONEPAGERS:
        if not md.exists():
            print(f"[SKIP] Missing {md}")
            continue
        md_to_pdf(md, pdf)

if __name__ == "__main__":
    build_heatmap()
    build_onepagers()
    print("[DONE] build_all complete")

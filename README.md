# KPMG Tech Risk Mini-Projects (Ready-to-Run)

## Quick Start
```bash
cd kpmg_tech_risk_miniprojects
python3 -m venv .venv && source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt

# Generate heat map + PDFs in one shot:
python build_all.py
```

Artifacts land in `grc/artifacts/` and PDFs in repo root.

## Individual Commands
```bash
# Heat map only
python tools/make_risk_heatmap.py grc/risk_register.csv grc/artifacts/risk_heatmap.png

# Convert one-pagers (requires pandoc or pypandoc)
pandoc grc/docs/GRC_OnePager.md -o GRC_OnePager.pdf --pdf-engine=xelatex
pandoc grc/iam/IAM_OnePager.md -o IAM_OnePager.pdf --pdf-engine=xelatex
pandoc grc/dataprotection/DataProtection_OnePager.md -o DataProtection_OnePager.pdf --pdf-engine=xelatex
pandoc grc/ir/IR_OnePager.md -o IR_OnePager.pdf --pdf-engine=xelatex
```

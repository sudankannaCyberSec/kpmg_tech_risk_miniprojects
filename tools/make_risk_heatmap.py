#!/usr/bin/env python3
"""
Auto-generate a 5x5 Risk Heat Map from a CSV (likelihood, impact in 1..5).
Usage:
  python tools/make_risk_heatmap.py grc/risk_register.csv grc/artifacts/risk_heatmap.png
"""
import sys
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib
from pathlib import Path

def main(in_csv, out_png):
    df = pd.read_csv(in_csv)
    required = {"risk_id","title","likelihood","impact"}
    if not required.issubset(df.columns):
        missing = required - set(df.columns)
        raise SystemExit(f"ERROR: Missing required columns: {sorted(missing)}")

    # Clamp to [1,5]
    df["likelihood"] = df["likelihood"].clip(1,5).astype(int)
    df["impact"] = df["impact"].clip(1,5).astype(int)

    # Build 5x5 grid counts
    grid = [[0]*5 for _ in range(5)]
    labels = [["" for _ in range(5)] for _ in range(5)]
    for _, r in df.iterrows():
        li = int(r["likelihood"]) - 1
        im = int(r["impact"]) - 1
        grid[im][li] += 1

    # Plot
    fig, ax = plt.subplots(figsize=(8,8))
    im = ax.imshow(grid, origin="lower", extent=(0.5,5.5,0.5,5.5), aspect="equal")

    # Use a simple red-yellow-green style without specifying colors explicitly
    # (Let matplotlib choose default colormap; user can change later.)
    for y in range(1,6):
        for x in range(1,6):
            count = grid[y-1][x-1]
            if count:
                ax.text(x, y, str(count), ha="center", va="center", fontsize=12, weight="bold")

    # Axis labels and ticks
    ax.set_xlabel("Likelihood (1 = Rare  …  5 = Almost Certain)")
    ax.set_ylabel("Impact (1 = Low  …  5 = Severe)")
    ax.set_xticks(range(1,6))
    ax.set_yticks(range(1,6))
    ax.set_title("Risk Heat Map")

    # Grid lines
    ax.set_xlim(0.5,5.5)
    ax.set_ylim(0.5,5.5)
    ax.set_xticks([i+0.5 for i in range(5)], minor=True)
    ax.set_yticks([i+0.5 for i in range(5)], minor=True)
    ax.grid(which="minor", linestyle=":", linewidth=0.8)

    out_png = Path(out_png)
    out_png.parent.mkdir(parents=True, exist_ok=True)
    fig.tight_layout()
    fig.savefig(out_png, dpi=200)
    print(f"[OK] Wrote {out_png}")

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python tools/make_risk_heatmap.py <risk_register.csv> <out.png>")
        sys.exit(2)
    main(sys.argv[1], sys.argv[2])

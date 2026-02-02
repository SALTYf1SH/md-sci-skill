#!/usr/bin/env python3
"""
Generate Plots from Metrics (Enhanced)
--------------------------------------
Publication-quality plotter:
- Dual Y-Axis (Loss vs Accuracy)
- smoothed curves
- High DPI
- SciencePlots style emulation
"""

import argparse
import sys
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
from pathlib import Path

def setup_science_style():
    """Sets up a Matplotlib style that mimics SciencePlots."""
    plt.rcParams.update({
        'font.family': 'sans-serif',
        'font.sans-serif': ['Arial', 'DejaVu Sans'],
        'font.size': 10,
        'axes.labelsize': 12,
        'axes.titlesize': 12,
        'xtick.labelsize': 10,
        'ytick.labelsize': 10,
        'legend.fontsize': 10,
        'figure.figsize': (8, 5),
        'figure.dpi': 300,
        'axes.grid': True,
        'grid.alpha': 0.3,
        'lines.linewidth': 2,
    })

def smooth_curve(scalars, weight=0.6):
    """Smoothes a list of scalars using EMA."""
    last = scalars[0]
    smoothed = []
    for point in scalars:
        smoothed_val = last * weight + (1 - weight) * point
        smoothed.append(smoothed_val)
        last = smoothed_val
    return np.array(smoothed)

def main():
    parser = argparse.ArgumentParser(description="Generate publication-ready plots.")
    parser.add_argument("csv_file", help="Path to metrics.csv")
    parser.add_argument("--out-dir", default="assets/results", help="Output directory for images.")
    parser.add_argument("--smooth", type=float, default=0.6, help="Smoothing factor (0-1).")
    
    args = parser.parse_args()
    
    csv_path = Path(args.csv_file).resolve()
    if not csv_path.exists():
        print(f"Error: File not found: {csv_path}")
        return 1
    
    out_dir = Path(args.out_dir).resolve()
    out_dir.mkdir(parents=True, exist_ok=True)
    
    setup_science_style()
    
    try:
        df = pd.read_csv(csv_path)
    except Exception as e:
        print(f"Error reading CSV: {e}")
        return 1
        
    print(f"Loaded {len(df)} rows. Columns: {list(df.columns)}")
    
    # 1. Identify X-Axis
    x_col = None
    for cand in ["epoch", "step", "episode", "iteration"]:
        if cand in df.columns:
            x_col = cand
            break
    if not x_col:
        x_col = "index"
        df["index"] = df.index

    # 2. Identify Metrics Groups
    # Heuristic: "loss" goes to left axis, "acc" or "score" or "reward" goes to right axis
    cols = [c for c in df.columns if c != x_col and pd.api.types.is_numeric_dtype(df[c])]
    
    loss_cols = [c for c in cols if "loss" in c.lower()]
    metric_cols = [c for c in cols if c not in loss_cols]
    
    # 3. Generate Combo Plot (Loss + First Metric)
    if loss_cols and metric_cols:
        fig, ax1 = plt.subplots(figsize=(10, 6))
        
        # Left Axis: Loss
        color = 'tab:red'
        ax1.set_xlabel(x_col.capitalize())
        ax1.set_ylabel('Loss', color=color, fontweight='bold')
        
        for c in loss_cols:
            raw_data = df[c].values
            if len(raw_data) > 20: # Only smooth if enough points
                line_data = smooth_curve(raw_data, args.smooth)
                alpha = 1.0
                ax1.plot(df[x_col], raw_data, color=color, alpha=0.2, linewidth=1) # Raw shadow
            else:
                line_data = raw_data
                alpha = 1.0
                
            ax1.plot(df[x_col], line_data, color=color, label=c, alpha=alpha)
            
        ax1.tick_params(axis='y', labelcolor=color)
        
        # Right Axis: Metric
        ax2 = ax1.twinx() 
        color = 'tab:blue'
        ax2.set_ylabel('Metric / Reward', color=color, fontweight='bold')
        
        for i, c in enumerate(metric_cols):
            # cycle colors for multiple metrics
            c_color = plt.cm.viridis(0.1 + i * 0.2)
            
            raw_data = df[c].values
            if len(raw_data) > 20:
                line_data = smooth_curve(raw_data, args.smooth)
                ax2.plot(df[x_col], raw_data, color=c_color, alpha=0.2, linewidth=1)
            else:
                line_data = raw_data
                
            ax2.plot(df[x_col], line_data, color=c_color, label=c, linestyle='--')
            
        ax2.tick_params(axis='y', labelcolor=color)
        
        # Combined Legend
        lines1, labels1 = ax1.get_legend_handles_labels()
        lines2, labels2 = ax2.get_legend_handles_labels()
        ax2.legend(lines1 + lines2, labels1 + labels2, loc='upper center', bbox_to_anchor=(0.5, 1.15), ncol=3, frameon=False)
        
        plt.tight_layout()
        out_path = out_dir / "training_overview.png"
        plt.savefig(out_path, dpi=300, bbox_inches='tight')
        print(f"Saved Combo Plot: {out_path}")
        plt.close()

    # 4. Generate Individual Distribution Plots (Histograms)
    for c in cols:
        plt.figure(figsize=(6, 4))
        sns.histplot(df[c], kde=True, color='purple', alpha=0.3)
        plt.title(f"Distribution of {c}")
        plt.xlabel(c)
        plt.tight_layout()
        out_path = out_dir / f"dist_{c}.png"
        plt.savefig(out_path, dpi=300)
        plt.close()
        
    return 0

if __name__ == "__main__":
    sys.exit(main())

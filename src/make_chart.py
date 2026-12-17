"""Draws extra/results_chart.png from evaluation/results.json (plain matplotlib, no model)."""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).parent.parent
s = json.loads((ROOT / "evaluation" / "results.json").read_text("utf-8"))["summary"]
groups = [("Real farmers\n(KCC, 44 specific)", "KCC real farmers", "all"), ("Held-out\n(40 situations)", "held-out", "all"),
          ("Catalogue\n(47 random schemes)", "catalogue", "all"), ("Held-out\ncross-language", "held-out", "cross")]
kw = [s[f"{q}:bm25"][k]["hit@1"] * 100 for _, q, k in groups]
p2 = [s[f"{q}:dense+rules"][k]["hit@1"] * 100 for _, q, k in groups]
fig, ax = plt.subplots(figsize=(8, 4.2), dpi=150)
x = range(len(groups))
b1 = ax.bar([i - 0.2 for i in x], kw, 0.4, label="Keyword search (BM25)", color="#b8bcc4")
b2 = ax.bar([i + 0.2 for i in x], p2, 0.4, label="Scheme Saathi (Param 2 Embedding + state rule)", color="#1f5fbf")
for bars in (b1, b2):
    for b in bars:
        ax.text(b.get_x() + b.get_width() / 2, b.get_height() + 1.5, f"{b.get_height():.0f}%", ha="center", fontsize=9)
ax.set_xticks(list(x), [g[0] for g in groups])
ax.set_ylim(0, 110); ax.set_ylabel("Right scheme ranked first (%)\namong 4,706 schemes")
ax.spines[["top", "right"]].set_visible(False)
ax.legend(frameon=False, loc="upper center", bbox_to_anchor=(0.5, 1.12), ncol=2)
fig.tight_layout()
(ROOT / "extra").mkdir(exist_ok=True)
fig.savefig(ROOT / "extra" / "results_chart.png")
print("saved")

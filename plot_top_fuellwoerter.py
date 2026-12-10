from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

from fuellwoerter_top import fuellwoerter_top


def plot_top_fuellwoerter(records, plots_dir=None, n=20):
    """Häufigste Füllwörter über alle Transkripte aggregieren; True wenn PNG geschrieben."""
    parts = [r.get("text") or r.get("clean") or "" for r in records]
    parts = [p for p in parts if p.strip()]
    if not parts:
        return False
    top = fuellwoerter_top("\n".join(parts), n=n)
    if not top:
        return False
    labels, values = zip(*top)

    out = Path(plots_dir) if plots_dir else Path(__file__).parent / "plots"
    out.mkdir(exist_ok=True)
    path = out / "top_fuellwoerter.png"

    fig_h = max(4.0, len(labels) * 0.32)
    fig, ax = plt.subplots(figsize=(8, fig_h))
    ax.barh(list(labels), list(values), color="#b05a30")
    ax.invert_yaxis()
    ax.set_xlabel("Häufigkeit")
    ax.set_ylabel("Füllwort")
    ax.set_title(f"Top {n} Füllwörter (alle Aufnahmen, {sum(values)} Tokens)")
    fig.tight_layout()
    fig.savefig(path, dpi=120)
    plt.close(fig)
    print(f"{path}  top: {', '.join(f'{w}={c}' for w, c in top[:5])}")
    return True


if __name__ == "__main__":
    from sammle_records import sammle_records

    plot_top_fuellwoerter(sammle_records())
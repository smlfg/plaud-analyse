from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt


def plot_zeit_fuellwoerter_abs(records, wort, plots_dir=None):
    """Absolute Anzahl eines konkreten Füllworts pro Transkript über die Zeit; True wenn PNG geschrieben."""
    rows = [r for r in records if r.get("start") is not None and r.get("text") is not None]
    if not rows:
        return False
    rows.sort(key=lambda r: r["start"])
    from fuellwoerter_count import fuellwoerter_count

    counts = [fuellwoerter_count(r["text"], wort=wort) for r in rows]
    dates = [r["start"] for r in rows]

    out = Path(plots_dir) if plots_dir else Path(__file__).parent / "plots"
    out.mkdir(exist_ok=True)
    safe = wort.replace("/", "_")
    path = out / f"zeit_fuellwoerter_{safe}.png"

    fig, ax = plt.subplots(figsize=(10, 4.5))
    ax.plot(dates, counts, marker="o", linestyle="-", color="#b05a30")
    ax.set_title(f'Füllwort "{wort}" — absolute Anzahl pro Transkript über die Zeit')
    ax.set_xlabel("Datum")
    ax.set_ylabel(f'Anzahl "{wort}"')
    ax.grid(True, alpha=0.3)
    fig.autofmt_xdate()
    fig.tight_layout()
    fig.savefig(path, dpi=120)
    plt.close(fig)
    print(f"{path}  gesamt {wort}: {sum(counts)} ueber {len(rows)} Transkripte")
    return True


if __name__ == "__main__":
    from sammle_records import sammle_records

    plot_zeit_fuellwoerter_abs(sammle_records(), wort="ähm")
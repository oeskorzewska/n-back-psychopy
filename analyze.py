"""Raport z jednej sesji:  python analyze.py data/P01_....csv"""
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

import config as C


def block_table(df):
    test = df[(df.phase == "test") & (df.evaluated == 1)]
    rows = []
    for b, g in test.groupby("block"):
        hits = g[g.outcome == "hit"]
        rows.append(dict(
            block=int(b), n=int(g.n.iloc[0]), prob=len(g),
            accuracy=g.outcome.isin(["hit", "cr"]).mean(),
            hits=(g.outcome == "hit").sum(), misses=(g.outcome == "miss").sum(),
            false_alarms=(g.outcome == "fa").sum(), correct_rej=(g.outcome == "cr").sum(),
            mean_rt_ms=hits.rt_ms.mean(),
        ))
    return pd.DataFrame(rows)


def main(path):
    df = pd.read_csv(path)
    blocks = block_table(df)
    base = path.rsplit(".", 1)[0]
    if blocks.empty:
        print("Brak ukończonych prób testowych w pliku.")
        return
    reached = blocks[blocks.accuracy >= C.UP_ACC].n.max()
    reached = 0 if pd.isna(reached) else int(reached)

    fig, ax = plt.subplots(figsize=(7, 3.5))
    ax.step(blocks.block, blocks.n, where="mid", marker="o", label="poziom n")
    ax.set_xlabel("blok"); ax.set_ylabel("n")
    ax2 = ax.twinx()
    ax2.plot(blocks.block, blocks.accuracy, "s--", color="tab:orange", label="trafność")
    ax2.set_ylim(0, 1.05); ax2.set_ylabel("trafność")
    ax.set_title("Przebieg sesji")
    fig.tight_layout(); fig.savefig(base + "_wykres.png", dpi=120)

    report = [
        f"# Raport n-back: {df.participant.iloc[0]}", "",
        f"- Osiągnięty poziom (trafność >= {C.UP_ACC:.0%}): **{reached}-back**",
        f"- Ukończone bloki: {len(blocks)}/{C.N_BLOCKS}",
        f"- Średnia trafność: {blocks.accuracy.mean():.1%}",
        f"- Średni czas reakcji (trafienia): {blocks.mean_rt_ms.mean():.0f} ms", "",
        blocks.round(3).to_markdown(index=False), ""
    ]
    with open(base + "_raport.md", "w", encoding="utf-8") as f:
        f.write("\n".join(report))
    print("\n".join(report))


if __name__ == "__main__":
    main(sys.argv[1])

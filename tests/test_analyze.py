import os, sys, random
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import pandas as pd
import analyze, logic


def fake_session(path):
    rng, rows, n = random.Random(1), [], 1
    for b in range(1, 6):
        seq, tgt = logic.make_sequence(n, 20, 0.3, "BCDFG", rng)
        outs = []
        for t, (l, is_t) in enumerate(zip(seq, tgt), 1):
            ev = t > n
            resp = is_t  # idealny uczestnik
            oc = logic.classify(is_t, resp) if ev else ""
            if ev: outs.append(oc)
            rows.append(dict(participant="T1", phase="test", block=b, trial=t, n=n, letter=l,
                             is_target=int(is_t), evaluated=int(ev), response=int(resp),
                             outcome=oc, rt_ms=600.0 if resp else None))
        n = logic.next_n(n, logic.accuracy(outs), 0.85, 0.70, 1, 5)
    pd.DataFrame(rows).to_csv(path, index=False)


def test_report_is_created(tmp_path):
    p = str(tmp_path / "T1.csv")
    fake_session(p)
    analyze.main(p)
    assert (tmp_path / "T1_raport.md").exists() and (tmp_path / "T1_wykres.png").exists()
    t = analyze.block_table(pd.read_csv(p))
    assert list(t.n) == [1, 2, 3, 4, 5] and (t.accuracy == 1.0).all()

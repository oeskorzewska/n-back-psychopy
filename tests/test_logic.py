import os, sys, random
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import pytest
import logic

L = "BCDFG"

@pytest.mark.parametrize("n", [1, 2, 3, 4, 5])
def test_sequence_target_means_match_n_back(n):
    for seed in range(30):
        seq, tgt = logic.make_sequence(n, 20, 0.3, L, random.Random(seed))
        assert len(seq) == n + 20 and sum(tgt) == 6
        assert not any(tgt[:n])
        for i in range(n, len(seq)):
            assert (seq[i] == seq[i - n]) == tgt[i]

@pytest.mark.parametrize("t,r,e", [(True, True, "hit"), (True, False, "miss"),
                                   (False, True, "fa"), (False, False, "cr")])
def test_classify(t, r, e):
    assert logic.classify(t, r) == e

def test_accuracy():
    assert logic.accuracy(["hit", "cr", "miss", "fa"]) == 0.5
    assert logic.accuracy([]) == 0.0

@pytest.mark.parametrize("n,acc,exp", [(1, 1.0, 2), (2, 0.85, 3), (2, 0.84, 2), (3, 0.70, 3),
                                       (3, 0.69, 2), (1, 0.0, 1), (5, 1.0, 5)])
def test_next_n(n, acc, exp):
    assert logic.next_n(n, acc, 0.85, 0.70, 1, 5) == exp


@pytest.mark.parametrize("n,acc,exp_n,word", [
    (1, 0.90, 2, "wyższy"), (3, 0.50, 2, "niższy"), (2, 0.78, 2, "tym samym"),
    (5, 0.95, 5, "najwyższym"), (1, 0.40, 1, "najniższym")])
def test_decision_message(n, acc, exp_n, word):
    new_n, text = logic.decision(n, acc, 0.85, 0.70, 1, 5)
    assert new_n == exp_n and word in text

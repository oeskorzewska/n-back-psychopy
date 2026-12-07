"""Logika zadania n-back"""
import random


def make_sequence(n, n_eval, p_target, letters, rng=None):
    """Zwraca (litery, czy_cel). Pierwsze n liter nie może być celem.
    Cel = litera taka sama jak n pozycji wcześniej."""
    rng = rng or random.Random()
    n_targets = round(p_target * n_eval)
    target_pos = set(rng.sample(range(n, n + n_eval), n_targets))
    seq, is_target = [], []
    for i in range(n + n_eval):
        if i < n:
            seq.append(rng.choice(letters))
        elif i in target_pos:
            seq.append(seq[i - n])
        else:  # nie-cel: musi się różnić od litery sprzed n prób
            seq.append(rng.choice([l for l in letters if l != seq[i - n]]))
        is_target.append(i in target_pos)
    return seq, is_target


def classify(is_target, responded):
    """hit / miss / fa (fałszywy alarm) / cr (poprawne odrzucenie)."""
    if is_target:
        return "hit" if responded else "miss"
    return "fa" if responded else "cr"


def accuracy(outcomes):
    """Trafność = (hit + cr) / wszystkie oceniane próby."""
    outcomes = list(outcomes)
    if not outcomes:
        return 0.0
    good = sum(o in ("hit", "cr") for o in outcomes)
    return good / len(outcomes)


def next_n(n, acc, up, down, n_min, n_max):
    """REGUŁA ADAPTACJI:
    acc >= up   -> n + 1 (max n_max)
    acc <  down -> n - 1 (min n_min)
    w przeciwnym razie bez zmian."""
    if acc >= up:
        return min(n + 1, n_max)
    if acc < down:
        return max(n - 1, n_min)
    return n

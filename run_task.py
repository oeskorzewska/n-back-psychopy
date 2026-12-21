"""Zadanie n-back (PsychoPy). Uruchom:  python run_task.py"""
import csv
import os
import random
from datetime import datetime

from psychopy import core, event, gui, visual

import config as C
import logic

FIELDS = ["participant", "phase", "block", "trial", "n", "letter",
          "is_target", "evaluated", "response", "outcome", "rt_ms"]

INSTRUCTION = (
    "Zadanie n-back\n\n"
    "Na ekranie pojawiają się litery, jedna po drugiej.\n"
    "Naciśnij SPACJĘ, gdy litera jest TAKA SAMA jak litera\n"
    "pokazana n pozycji wcześniej. Gdy nie jest - nic nie rób.\n\n"
    "Przykład dla 2-back:  K  T  K  <- trzecia litera to cel.\n\n"
    "Odpowiadaj szybko i dokładnie. ESC przerywa zadanie.\n\n"
    "Naciśnij SPACJĘ, aby zacząć trening."
)


class Quit(Exception):
    pass


def show(win, text, keys=("space",)):
    visual.TextStim(win, text=text, height=0.04, wrapWidth=1.5).draw()
    win.flip()
    if C.QUIT_KEY in event.waitKeys(keyList=list(keys) + [C.QUIT_KEY]):
        raise Quit


def run_trial(win, stim, fix, clock, fps, letter):
    """Litera przez STIM_SEC, potem krzyżyk do końca TRIAL_SEC.
    Zwraca (czy_nacisnięto, rt_ms)."""
    n_stim = round(C.STIM_SEC * fps)
    n_total = round(C.TRIAL_SEC * fps)
    event.clearEvents()
    pressed, rt = False, None
    for frame in range(n_total):
        if frame < n_stim:
            stim.text = letter
            stim.draw()
        else:
            fix.draw()
        if frame == 0:
            win.callOnFlip(clock.reset)
        win.flip()
        for key, t in event.getKeys(keyList=[C.RESP_KEY, C.QUIT_KEY], timeStamped=clock):
            if key == C.QUIT_KEY:
                raise Quit
            if not pressed:
                pressed, rt = True, round(t * 1000, 1)
    return pressed, rt


def run_block(win, stim, fix, clock, fps, writer, pid, phase, block, n, n_eval):
    seq, targets = logic.make_sequence(n, n_eval, C.TARGET_PROB, C.LETTERS)
    title = "TRENING" if phase == "training" else f"Blok {block}/{C.N_BLOCKS}"
    show(win, f"{title}\n\n{n}-back\n\nSPACJA = start")
    outcomes = []
    for t, (letter, is_t) in enumerate(zip(seq, targets), start=1):
        pressed, rt = run_trial(win, stim, fix, clock, fps, letter)
        evaluated = t > n
        outcome = logic.classify(is_t, pressed) if evaluated else ""
        writer.writerow(dict(participant=pid, phase=phase, block=block, trial=t, n=n,
                             letter=letter, is_target=int(is_t), evaluated=int(evaluated),
                             response=int(pressed), outcome=outcome, rt_ms=rt))
        if evaluated:
            outcomes.append(outcome)
    return logic.accuracy(outcomes)


def main():
    info = {"kod uczestnika": "", "pełny ekran": C.FULLSCREEN}
    if not gui.DlgFromDict(info, title="N-back").OK:
        return
    pid = info["kod uczestnika"].strip() or "P00"

    os.makedirs(C.DATA_DIR, exist_ok=True)
    path = os.path.join(C.DATA_DIR, f"{pid}_{datetime.now():%Y%m%d_%H%M%S}.csv")
    f = open(path, "w", newline="", encoding="utf-8", buffering=1)  # zapis wiersz po wierszu
    writer = csv.DictWriter(f, fieldnames=FIELDS)
    writer.writeheader()

    win = visual.Window(size=C.WINDOW_SIZE, fullscr=info["pełny ekran"],
                        color="black", units="height")
    fps = win.getActualFrameRate() or 60.0
    stim = visual.TextStim(win, text="", height=0.15)
    fix = visual.TextStim(win, text="+", height=0.08)
    clock = core.Clock()

    try:
        show(win, INSTRUCTION)
        acc = run_block(win, stim, fix, clock, fps, writer, pid, "training", 0,
                        C.TRAIN_N, C.TRAIN_TRIALS)
        show(win, f"Koniec treningu.\n\nTwój wynik: {acc:.0%} poprawnych odpowiedzi.\n\n"
                  "SPACJA = zadanie właściwe")

        n = C.N_START
        for b in range(1, C.N_BLOCKS + 1):
            acc = run_block(win, stim, fix, clock, fps, writer, pid, "test", b, n,
                            C.TRIALS_PER_BLOCK)
            n, msg = logic.decision(n, acc, C.UP_ACC, C.DOWN_ACC, C.N_MIN, C.N_MAX)
            f.flush()
            last = b == C.N_BLOCKS
            show(win, f"Koniec bloku {b}/{C.N_BLOCKS}.\n\n"
                      f"Twój wynik: {acc:.0%} poprawnych odpowiedzi.\n\n"
                      f"{'To był ostatni blok.' if last else msg}\n\n"
                      "SPACJA = dalej")
        show(win, "Koniec. Dziękujemy!\n\nSPACJA = zakończ")
    except Quit:
        print("Przerwano klawiszem ESC - dane do tej pory zapisane.")
    finally:  # dane zostają także po przerwaniu
        f.close()
        win.close()
        print("Zapisano:", path)
        print("Raport:  python analyze.py", path)
        core.quit()


if __name__ == "__main__":
    main()

"""Wszystkie parametry w jednym miejscu"""

N_START = 1           # poziom na początku sesji
N_MIN, N_MAX = 1, 5   # zakres poziomów n
N_BLOCKS = 10         # liczba bloków testowych
TRIALS_PER_BLOCK = 20 # próby oceniane w bloku (do tego n prób początkowych)
TARGET_PROB = 0.30    # odsetek celów

UP_ACC = 0.85         # trafność >= -> n + 1
DOWN_ACC = 0.70       # trafność <  -> n - 1

LETTERS = "BCDFGHKLMNPRSTVZ"
STIM_SEC = 0.5        # czas pokazania litery
TRIAL_SEC = 2.5       # całkowity czas próby (okno odpowiedzi)
RESP_KEY = "space"
QUIT_KEY = "escape"

TRAIN_N = 1           # poziom treningu
TRAIN_TRIALS = 12     # próby oceniane w treningu

FULLSCREEN = False
DATA_DIR = "data"

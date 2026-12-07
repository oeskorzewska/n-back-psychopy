# Adaptacyjny n-back

Pomiar pamięci roboczej zadaniem n-back z automatycznym dopasowaniem trudności.

## Uruchomienie
```bash
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python run_task.py                 # sesja -> data/<kod>_<data>.csv
python analyze.py data/<plik>.csv  # raport .md + wykres .png obok pliku CSV
python -m pytest                   # testy logiki i analizy
```

## Pliki
| Plik | Co robi |
|---|---|
| `config.py` | wszystkie parametry (poziomy n, progi, czasy, liczba bloków) |
| `logic.py` | sekwencje, punktacja, reguła adaptacji (bez PsychoPy, testowalne) |
| `run_task.py` | zadanie w PsychoPy: instrukcja, trening, bloki, zapis CSV |
| `analyze.py` | raport z sesji: trafność, RT, osiągnięty poziom, wykres |
| `tests/` | testy pytest |
| `data/` | dane sesji |

## Reguła adaptacji
Po każdym bloku: trafność >= 85% -> n+1; < 70% -> n-1; inaczej bez zmian (n w [1, 5]).
Trafność = (trafienia + poprawne odrzucenia) / próby oceniane. Pierwsze n prób bloku
nie jest oceniane. Osiągnięty poziom = najwyższe n z trafnością >= 85%.

## Format CSV; jeden wiersz = próba
`participant, phase (training/test), block, trial, n, letter, is_target, evaluated,
response, outcome (hit/miss/fa/cr), rt_ms`

## Stan projektu (WP)
- [x] WP2 logika + testy
- [x] WP3 pierwsza działająca wersja zadania (instrukcja, trening, bloki, adaptacja)
- [x] WP5 prosty raport
- [ ] WP4 pseudonimizacja ID, status sesji przerwanej
- [ ] WP5 d', kontrola jakości danych
- [ ] WP6 sesje pilotażowe na prawdziwym ekranie, weryfikacja czasu bodźca

# Core cuts of the HY neuro and infection decks (10 Dec 2026)

Naven asked for the two big decks (149 and 153 cards) cut to the essentials for the last revision day.

**How the cards were chosen** (`score_cards.py`):
1. Every library question, real NEET item and attempt was matched to its closest card by TF-IDF.
2. Each card was scored on the questions that landed on it: real NEET item 6, each GT or mock appearance 1, topic-module appearance 0.3, and +1.5 when Naven lost or guessed it.
3. `select_core.py` keeps every card a real NEET item landed on, then adds the highest scorers up to 40.
4. Neuro also keeps SZ-02 (status ladder) by judgment, because status epilepticus matches poorly by text.

The card text is unchanged and card numbers match the full decks.

**Real NEET input:**
- `neuro_real.json`: 2024 and 2025 neuro recall items.
- `infection_real.json`: copied from `../infection/real_neet.json`.

The library and attempts files come from Drive `Trace › patterns` and are not stored in this public repo.

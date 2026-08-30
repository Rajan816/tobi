---
name: testing-cosmic-critter
description: Test the Cosmic Critter Catch Streamlit game end-to-end through its browser UI.
---

# Testing Cosmic Critter Catch

## Devin Secrets Needed

None.

## Setup

1. Install the pinned runtime:
   ```bash
   python -m pip install -r requirements.txt
   ```
2. Start the app:
   ```bash
   streamlit run code.py --server.headless true --server.port 8501
   ```
3. Verify `http://localhost:8501/_stcore/health` returns `ok`.
4. Open `http://localhost:8501` in Chrome.
5. At a 1024×768 desktop resolution, 80% browser zoom fits the full game and
   HUD in one recording.

## Primary UI flow

1. Confirm the start card, Score `0`, and three red heart lives.
2. Click `Play now!` and move the pointer across the bottom of the canvas.
3. Follow falling stars until Score is at least `1`.
4. Toggle sound off and on; verify `🔊 → 🔇 → 🔊`.
5. Pause and resume; verify `Game paused` and `Keep playing`.
6. Sweep the pointer repeatedly across the bottom to catch storm clouds. This
   might be faster and more reliable than chasing individual clouds through
   slow remote-desktop frames.
7. After three cloud hits, verify a game-over card and `Play again`.
8. Click `Play again`; verify Score `0`, Lives `❤️❤️❤️`, and gameplay resumes.

## Evidence

- Record the full browser flow with annotations.
- Capture full-screen screenshots for the start, scoring, pause, game-over, and
  restarted states.
- The game is rendered inside a Streamlit component iframe, but Chrome's
  stripped DOM still exposes HUD and overlay text for exact-value assertions.

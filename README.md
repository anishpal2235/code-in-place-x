# The Last Lighthouse

Fishing boats are waiting offshore, the beacon is dark, and the tide is rising. In this Python text adventure, you explore eight locations to recover a lens, a battery, and a gear. Two parts are enough to send a faint signal. All three can bring the boats home. Along the way, you can spend two precious tide ticks to rescue Mira, the lighthouse keeper.

## Run the game

Open a terminal in the folder containing [code-in-place.py](code-in-place.py) and run it with Python 3. The game uses only the Python standard library.

```sh
python code-in-place.py
```

If your Python 3 command is `python3`, use `python3 code-in-place.py`.

## Your first moves

You start at the harbor. Type `explore` to read the notice about the missing parts, then `map` to see how the island fits together. Both are free. Type `go village` to make your first journey. Each room lists its exits by name and number.

| Command | What it does |
| --- | --- |
| `go PLACE` or an exit number | Travel to a connected location. |
| `explore` | Read a local clue or try the room’s puzzle. |
| `hint` / `back` | At a puzzle prompt, get a clue or leave the puzzle. |
| `look` / `map` | Reread the current room or view the island map. |
| `bag` | Check your parts, Mira’s status, and the tide. |
| `rescue` | Free Mira when you reach the shore. |
| `light` | Activate the beacon at the lighthouse with at least two parts. |
| `help` / `quit` | List the commands or leave the game. |

## How the tide works

The tide starts at **0**. Each journey or wrong puzzle answer costs **1 tick**, and rescuing Mira costs **2 ticks**. Reading clues, asking for hints, answering correctly, and lighting the beacon are free.

The storm arrives as soon as the tide reaches **18**, so you must reach the lighthouse and type `light` while the counter is **17 or lower**. Your timing, the parts you recover, and Mira’s fate determine which of four story endings you see.

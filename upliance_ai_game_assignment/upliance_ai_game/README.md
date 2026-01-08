# AI Game Referee – Rock Paper Scissors Plus (Google ADK)

## Overview
This project implements a minimal AI Game Referee chatbot that runs a 3-round game of Rock–Paper–Scissors–Plus using Google ADK principles. The system validates user input, enforces rules, tracks state, and produces clear round-by-round feedback in a CLI interface.

---

## State Model
Game state is stored in a structured `GameState` model containing:
- round
- max_rounds
- user_score
- bot_score
- user_bomb_used
- bot_bomb_used
- game_over

State persists across turns and is mutated only through tools.

---

## Agent and Tools
A single ADK Agent orchestrates the flow of the game.

Tools:
- **validate_move** – Validates user input and bomb usage.
- **resolve_round** – Determines round winner based on rules.
- **update_game_state** – Updates scores, round count, and bomb usage.

This cleanly separates intent understanding, game logic, and state mutation.

---

## Tradeoffs
- CLI-based interface for simplicity.
- Random bot strategy.
- In-memory state only.

---

## Google ADK Note
The official Google ADK package is not publicly installable. A lightweight local stub (`google/adk.py`) is included to simulate the Agent and tool interfaces for local execution.

---

## How to Run
```bash
python main.py

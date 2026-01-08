from google.adk import Agent, tool
from pydantic import BaseModel
import random

# ---------------------------
# Structured State Model
# ---------------------------

class GameState(BaseModel):
    round: int = 1
    max_rounds: int = 3
    user_score: int = 0
    bot_score: int = 0
    user_bomb_used: bool = False
    bot_bomb_used: bool = False
    game_over: bool = False


state = GameState()
VALID_MOVES = ["rock", "paper", "scissors", "bomb"]

# ---------------------------
# ADK TOOLS
# ---------------------------

@tool
def validate_move(move: str) -> dict:
    """Validate user move and bomb usage."""
    move = move.lower().strip()

    if move not in VALID_MOVES:
        return {"valid": False, "reason": "Invalid move"}

    if move == "bomb" and state.user_bomb_used:
        return {"valid": False, "reason": "Bomb already used"}

    return {"valid": True, "move": move}


@tool
def resolve_round(user_move: str, bot_move: str) -> str:
    """Resolve winner of a round."""
    if user_move == bot_move:
        return "draw"

    if user_move == "bomb" and bot_move != "bomb":
        return "user"

    if bot_move == "bomb" and user_move != "bomb":
        return "bot"

    rules = {
        "rock": "scissors",
        "scissors": "paper",
        "paper": "rock"
    }

    return "user" if rules[user_move] == bot_move else "bot"


@tool
def update_game_state(result: str, user_move: str, bot_move: str) -> dict:
    """Update persistent game state."""
    global state

    if user_move == "bomb":
        state.user_bomb_used = True

    if bot_move == "bomb":
        state.bot_bomb_used = True

    if result == "user":
        state.user_score += 1
    elif result == "bot":
        state.bot_score += 1

    state.round += 1

    if state.round > state.max_rounds:
        state.game_over = True

    return state.dict()


# ---------------------------
# Bot Logic
# ---------------------------

def bot_move() -> str:
    choices = ["rock", "paper", "scissors"]
    if not state.bot_bomb_used:
        choices.append("bomb")
    return random.choice(choices)


# ---------------------------
# ADK AGENT
# ---------------------------

agent = Agent(
    name="rps_referee",
    instructions="""
You are an AI referee for Rock Paper Scissors Plus.
Use the tools to validate moves, resolve rounds, and update game state.
Always enforce rules and show round results clearly.
""",
    tools=[validate_move, resolve_round, update_game_state]
)


# ---------------------------
# CLI LOOP
# ---------------------------

def explain_rules():
    print("\nRock–Paper–Scissors–Plus")
    print("1. Best of 3 rounds")
    print("2. Moves: rock, paper, scissors, bomb")
    print("3. Bomb beats all moves (once per game)")
    print("4. Bomb vs bomb = draw")
    print("5. Invalid input loses 1 point and wastes the round\n")


def main():
    explain_rules()

    while not state.game_over:
        print(f"\n--- Round {state.round} ---")
        user_input = input("Enter your move: ")

        validation = validate_move(user_input)
        bot = bot_move()

        # Handle invalid move with penalty
        if not validation["valid"]:
            print("Invalid move. You lose 1 point and the round is wasted.")
            print(f"Bot played: {bot}")

            # Penalty
            state.user_score -= 1

            update_game_state("draw", "invalid", bot)
            print(f"Score → You: {state.user_score} | Bot: {state.bot_score}")
            continue

        user = validation["move"]
        result = resolve_round(user, bot)

        print(f"User played: {user}")
        print(f"Bot played: {bot}")

        if result == "user":
            print("You win this round.")
        elif result == "bot":
            print("Bot wins this round.")
        else:
            print("This round is a draw.")

        update_game_state(result, user, bot)
        print(f"Score → You: {state.user_score} | Bot: {state.bot_score}")

    print("\nGame Over")

    if state.user_score > state.bot_score:
        print("Final Result: User Wins")
    elif state.bot_score > state.user_score:
        print("Final Result: Bot Wins")
    else:
        print("Final Result: Draw")


if __name__ == "__main__":
    main()

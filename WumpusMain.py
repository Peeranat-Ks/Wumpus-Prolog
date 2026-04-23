"""
Wumpus World Python Template

Peeranat Kongsang 202200272
Adelaide Silverline Francis 202300155

Guideline:
1. Define the 4x4 hidden map here.
2. Start the agent at (1, 1).
3. Send percepts to Prolog with assert/1 through pyswip.
4. Ask Prolog which adjacent squares are proven safe.
5. Move only to safe, unvisited squares.
6. Stop when all gold is collected or no safe moves remain.
"""

from pyswip import Prolog


GRID_SIZE = 4


def create_prolog_engine():
    prolog = Prolog()
    prolog.consult("WumpusFact.pl")
    return prolog


def build_hidden_map():
    """Replace these placeholders with the actual world layout for your assignment."""
    return {
        "pits": {(3, 1), (3, 3),(4, 4)},
        "wumpus": (1, 3),
        "gold": {(2, 3), (4, 2)},
    }


def get_percepts(hidden_map, position):
    """Return the percepts at the current position."""
    x, y = position
    adjacent_positions = {
        (x - 1, y),
        (x + 1, y),
        (x, y - 1),
        (x, y + 1),
    }

    percepts = {
        "breeze": any(adj in hidden_map["pits"] for adj in adjacent_positions),
        "stench": hidden_map["wumpus"] in adjacent_positions,
        "glitter": position in hidden_map["gold"],
    }

    return percepts


def tell_prolog(prolog, position, percepts):
    """Assert the current percepts and visited state into the knowledge base."""
    x, y = position
    prolog.assertz(f"visited({x},{y})")

    if percepts["breeze"]:
        prolog.assertz(f"percept_breeze({x},{y})")
    if percepts["stench"]:
        prolog.assertz(f"percept_stench({x},{y})")


def ask_safe_moves(prolog, position):
    """Query Prolog for adjacent squares that are proven safe."""
    x, y = position
    query = f"is_safe(X,Y), adjacent({x},{y},X,Y), \+ visited(X,Y)"
    return list(prolog.query(query))


def choose_next_move(safe_moves):
    """Pick the next square from the safe-move list."""
    if not safe_moves:
        return None
    move = safe_moves[0]
    return move["X"], move["Y"]


def run_agent():
    prolog = create_prolog_engine()
    hidden_map = build_hidden_map()

    current_position = (1, 1)
    collected_gold = 0
    collected_locations = []
    visited_path = [current_position]

    while True:
        percepts = get_percepts(hidden_map, current_position)
        tell_prolog(prolog, current_position, percepts)

        if percepts["glitter"] and current_position in hidden_map["gold"]:
            hidden_map["gold"].remove(current_position)
            collected_gold += 1
            collected_locations.append(current_position)

        if collected_gold >= 2:
            break

        safe_moves = ask_safe_moves(prolog, current_position)
        next_position = choose_next_move(safe_moves)

        if next_position is None:
            break

        current_position = next_position
        visited_path.append(current_position)

    print("Collected gold:", collected_gold)
    print("Gold locations:", collected_locations)
    print("Visited path:", visited_path)


if __name__ == "__main__":
    run_agent()
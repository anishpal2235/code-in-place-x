"""The Last Lighthouse: a small console adventure, using only standard Python.

Run with: python main.py
The map, puzzles, and story can be customized in the dictionaries below.
"""

import textwrap


MAX_TIDE = 18
PARTS = {"lens", "battery", "gear"}

ROOMS = {
    "harbor": {
        "name": "The Harbor",
        "story": "Fishing boats wait offshore. Above them, the lighthouse is dark. "
                 "You have until high tide to bring its beacon back to life.",
        "exits": ["village", "shore", "cliffs"],
        "explore": "A notice reads: LENS at the observatory; BATTERY at the "
                   "workshop; GEAR aboard the wreck. The lighthouse can send a "
                   "faint signal with any two parts, but all three make it safe.",
    },
    "village": {
        "name": "Lantern Village",
        "story": "Rain taps on shuttered windows. A workshop sign swings overhead.",
        "exits": ["harbor", "workshop"],
        "explore": "A chalk message says: Keeper Mira went to the shore. "
                   "Please bring her home. Beside it: Every journey costs one "
                   "tide tick. Reading, hints, and checking supplies are free.",
    },
    "workshop": {
        "name": "The Clockmaker's Workshop",
        "story": "A charged battery sits inside a locked cabinet.",
        "exits": ["village"],
        "puzzle": "battery",
    },
    "shore": {
        "name": "The Storm Shore",
        "story": "Waves race over the sand. A wreck rests beyond a shallow inlet.",
        "exits": ["harbor", "wreck"],
        "explore": "Mira, the lighthouse keeper, is trapped beside a fallen boat. "
                   "You can rescue her here for two tide ticks. She can reach "
                   "shelter herself once you free her.",
    },
    "wreck": {
        "name": "The Wreck of the Starling",
        "story": "A brass gear is secured inside the ship's old navigation chest.",
        "exits": ["shore"],
        "puzzle": "gear",
    },
    "cliffs": {
        "name": "The Windward Cliffs",
        "story": "Two paths fork: one climbs to the observatory; "
                 "the other leads to the lighthouse.",
        "exits": ["harbor", "observatory", "lighthouse"],
        "explore": "From here you can see the whole island. The beacon needs "
                   "a lens to focus light, a battery for power, and a gear "
                   "to turn its beam. Use 'map' to plan your route.",
    },
    "observatory": {
        "name": "The Hilltop Observatory",
        "story": "A polished lens rests beneath a dome of painted stars.",
        "exits": ["cliffs"],
        "puzzle": "lens",
    },
    "lighthouse": {
        "name": "The Last Lighthouse",
        "story": "The lantern room trembles in the wind. The empty mechanism "
                 "waits for the parts you have carried here.",
        "exits": ["cliffs"],
        "explore": "Use 'light' to install your parts and finish your journey. "
                   "Two parts produce a weak signal. Three restore the beacon. "
                   "Lighting takes no tide ticks, but you must arrive before "
                   "the tide reaches 18.",
    },
}

PUZZLES = {
    "battery": {
        "question": "The cabinet dial reads: 2, 4, 8, 16, __. "
                    "What number comes next?",
        "answers": {"32", "thirty two", "thirty-two"},
        "hint": "Each number is twice the one before it.",
        "success": "The cabinet clicks open. You take the charged battery.",
    },
    "gear": {
        "question": "The chest shows: NORTH -> EAST -> SOUTH -> __. "
                    "Which direction completes the clockwise turn?",
        "answers": {"west", "w"},
        "hint": "Think of the four directions on a compass, moving clockwise.",
        "success": "The compass lock turns. You lift out the brass gear.",
    },
    "lens": {
        "question": "Three stars carry the numbers 3, 5, and 7. "
                    "An inscription says: 'Add our lights to open the sky.' "
                    "What is the code?",
        "answers": {"15", "fifteen"},
        "hint": "Add all three numbers together: 3 + 5 + 7.",
        "success": "The dome opens. You carefully pack the lighthouse lens.",
    },
}

MAP = """
                    [Workshop]
                         |
                     [Village]
                         |
    [Wreck]--[Shore]--[Harbor]--[Cliffs]--[Observatory]
                                    |
                               [Lighthouse]
"""

HELP = """Commands:
  go PLACE  Travel to a connected place, for example: go village.
  1, 2, 3   Travel using an exit number shown in the room.
  explore   Read local clues or open the room's puzzle.
  rescue    Free Mira at the shore (costs two tide ticks).
  light     Activate the beacon at the lighthouse and end the game.
  look      Read the current room again.
  map       Show every path on the island.
  bag       Show your parts, rescue status, and remaining time.
  help      Show these instructions.
  quit      Leave the game.

Travel costs one tick; an incorrect puzzle answer costs one tick.
Hints, correct answers, and other commands cost no time.
At tide 18, the storm ends your journey. Arrive and light before then!
Inside a puzzle, type 'hint' for help or 'back' to leave it.
"""


def say(message):
    """Wrap story paragraphs so they are comfortable to read in a console."""
    print(textwrap.fill(message, width=76))


def new_game():
    """A dictionary holds all the changing information about one playthrough."""
    return {"place": "harbor", "bag": set(), "tide": 0,
            "rescued": False, "ending": None}


def show_room(state):
    room = ROOMS[state["place"]]
    print("\n" + "=" * 60)
    print(room["name"].upper() + " | Tide: " + str(state["tide"]) + "/18")
    say(room["story"])
    print("Exits: " + " | ".join(
        str(index + 1) + ". " + place
        for index, place in enumerate(room["exits"])))
    print("Try: explore, go PLACE, map, bag, help")


def spend_time(state, ticks):
    state["tide"] += ticks
    if state["tide"] >= MAX_TIDE:
        state["ending"] = "storm"
    elif state["tide"] >= MAX_TIDE - 4:
        say("The water is rising fast. Only "
            + str(MAX_TIDE - state["tide"]) + " tide ticks remain!")


def show_bag(state):
    print("\nParts: " + (", ".join(sorted(state["bag"])) or "none yet"))
    print("Still needed: " + (", ".join(sorted(PARTS - state["bag"])) or "nothing!"))
    print("Mira: " + ("safe in the village" if state["rescued"] else "not rescued"))
    print("Tide: " + str(state["tide"]) + "/18. You must finish before 18.")


def solve_puzzle(state, part):
    if part in state["bag"]:
        say("You already collected the " + part + ".")
        return
    puzzle = PUZZLES[part]
    say(puzzle["question"])
    print("Type your answer, 'hint', or 'back'.")
    while state["ending"] is None:
        answer = input("Answer > ").strip().lower()
        if answer == "back":
            return
        if answer in {"hint", "help"}:
            say(puzzle["hint"])
        elif not answer:
            print("Enter an answer, 'hint', or 'back'.")
        elif answer == "quit":
            state["ending"] = "quit"
            return
        elif answer in puzzle["answers"]:
            state["bag"].add(part)
            say(puzzle["success"])
            return
        else:
            say("The lock holds. One tide tick passes. Try again or use 'hint'.")
            spend_time(state, 1)


def handle_command(state, command):
    """Apply one command. Invalid input never costs the player time."""
    command = " ".join(command.strip().lower().split())
    room = ROOMS[state["place"]]
    if command in {"quit", "q", "exit"}:
        state["ending"] = "quit"
    elif command in {"help", "?"}:
        print(HELP)
    elif command == "map":
        print(MAP)
        print("You are at: " + state["place"])
    elif command in {"bag", "inventory", "status"}:
        show_bag(state)
    elif command == "look":
        show_room(state)
    elif command in {"explore", "search"}:
        if "puzzle" in room:
            solve_puzzle(state, room["puzzle"])
        else:
            say(room["explore"])
    elif command == "rescue":
        if state["place"] != "shore":
            say("Mira is at the shore. You must reach her first.")
        elif state["rescued"]:
            say("Mira is already safe. There is no need to spend more time here.")
        else:
            state["rescued"] = True
            say("You lift the broken timber. Mira thanks you and heads to "
                "shelter. The rescue takes two tide ticks.")
            spend_time(state, 2)
    elif command == "light":
        if state["place"] != "lighthouse":
            say("You need to be inside the lighthouse to activate its beacon.")
        elif len(state["bag"]) < 2:
            say("The mechanism needs at least two different parts. "
                "Use 'bag' to see what you still need.")
        elif len(state["bag"]) == 2:
            state["ending"] = "signal"
        else:
            state["ending"] = "home" if state["rescued"] else "beacon"
    elif command.startswith("go ") or command.isdecimal():
        if command.isdecimal():
            # Compare strings instead of converting an arbitrarily large input.
            choices = {str(i + 1): place for i, place in enumerate(room["exits"])}
            destination = choices.get(command)
        else:
            destination = command[3:]
        if destination not in room["exits"]:
            say("That is not a connected exit. Choose: " + ", ".join(room["exits"]))
        else:
            state["place"] = destination
            spend_time(state, 1)
            if state["ending"] is None:
                show_room(state)
    else:
        say("Choose a command such as 'explore', 'go village', or 'help'.")


def show_ending(state):
    endings = {
        "storm": ("THE STORM ARRIVES", "High tide cuts off the paths before "
                  "you can light the beacon. You take shelter and wait for "
                  "morning. Next time, plan your route and use puzzle hints."),
        "signal": ("A LIGHT IN THE RAIN", "The patched mechanism sends a "
                   "faint signal through the rain. The boats steer clear of "
                   "the rocks and wait offshore for daylight. You gave "
                   "them hope; one more part could have brought them home."),
        "beacon": ("THE BEACON RETURNS", "The restored beam sweeps across "
                   "the water. One by one, the boats return to the harbor. "
                   "But Mira is still stranded at the shore. When morning "
                   "comes, the villagers will go to find her."),
        "home": ("EVERYONE COMES HOME", "The beacon cuts through the storm. "
                 "Every boat reaches the harbor, and Mira watches from "
                 "shelter as the island shines again. You saved both "
                 "the light and the person who kept it burning."),
    }
    if state["ending"] == "quit":
        print("Thanks for playing. The island will be here when you return.")
        return
    title, story = endings[state["ending"]]
    print("\n" + "=" * 60)
    print("ENDING: " + title)
    say(story)
    if state["ending"] in {"storm", "signal"} and state["rescued"]:
        say("Because of your rescue, Mira is safe in the village.")
    print("Parts recovered: " + str(len(state["bag"])) + "/3")
    print("Mira rescued: " + ("yes" if state["rescued"] else "no"))
    print("Tide used: " + str(state["tide"]) + "/18")
    print("Discover all four story endings by taking different paths.")


def main():
    print("\nTHE LAST LIGHTHOUSE")
    print("An island. A storm. One chance to bring everyone home.\n")
    print(HELP)
    try:
        while True:
            state = new_game()
            show_room(state)
            while state["ending"] is None:
                handle_command(state, input("\nWhat will you do? > "))
            show_ending(state)
            if state["ending"] == "quit":
                break
            if input("\nPlay again? (yes/no) > ").strip().lower() not in {"yes", "y"}:
                break
    except (EOFError, KeyboardInterrupt):
        print("\nAdventure closed. Thanks for playing!")


if __name__ == "__main__":
    main()

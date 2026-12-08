def ask_choice(prompt, options):
    """Show numbered options and return a valid choice."""
    print(f"\n{prompt}")
    for number, option in enumerate(options, start=1):
        print(f"{number}. {option}")

    while True:
        answer = input("Enter a number: ").strip()
        if answer.isdigit() and 1 <= int(answer) <= len(options):
            return int(answer)
        print(f"Please enter a number from 1 to {len(options)}.")


def play_game():
    print("\nWelcome to The Lost Valley!")
    print("You wake up at the edge of a mysterious valley.")

    path = ask_choice(
        "Which way will you go?",
        ["Take the forest path", "Explore the dark cave", "Follow the river"],
    )

    if path == 1:
        choice = ask_choice(
            "The forest path splits in two.",
            ["Cross an old wooden bridge", "Follow a trail of glowing flowers"],
        )
        if choice == 1:
            print("\nThe bridge holds! You reach a village and find your way home.")
            print("Ending: A Safe Return")
        else:
            print("\nThe flowers lead you to a friendly fox who guides you out.")
            print("Ending: The Fox's Friend")
    elif path == 2:
        choice = ask_choice(
            "Inside the cave, you hear a rumble.",
            ["Investigate the sound", "Leave the cave"],
        )
        if choice == 1:
            print("\nYou discover a hidden room filled with sparkling gems.")
            print("Ending: The Cave Explorer")
        else:
            print("\nYou step outside just as a rockslide blocks the entrance.")
            print("Ending: Just in Time")
    else:
        choice = ask_choice(
            "The river is wide and fast.",
            ["Try swimming across", "Look for a way to make a raft"],
        )
        if choice == 1:
            print("\nThe current carries you to a sunny beach downstream.")
            print("Ending: The River's Shortcut")
        else:
            print("\nYour sturdy raft carries you safely to the other side.")
            print("Ending: The Clever Traveler")


def main():
    print("=== The Lost Valley ===")
    while True:
        play_game()
        replay = input("\nWould you like to play again? (yes/no): ").strip().lower()
        while replay not in ("yes", "y", "no", "n"):
            print("Please enter yes or no.")
            replay = input("Would you like to play again? (yes/no): ").strip().lower()
        if replay in ("no", "n"):
            print("\nThanks for playing!")
            break


if __name__ == "__main__":
    main()

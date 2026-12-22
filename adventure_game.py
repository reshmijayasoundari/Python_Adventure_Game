def start_game():
    # This function runs one round of the text-based adventure game.
    print("Welcome to the Python Adventure Game!")
    print("Your quest is to find a legendary treasure hidden in an ancient land.")

    player_name = input("What is your name? ")
    print(f"Welcome, {player_name}!")

    while True:
        print("\nChoose where you would like to go:")
        print("1. Explore the dark forest.")
        print("2. Enter the mysterious cave.")

        choice = input("Enter 1 or 2: ")

        if choice == "1":
            print(f"{player_name}, you have chosen the dark forest.")
            result = forest_path()
            if result == "cave":
                result = cave_path()
            break
        elif choice == "2":
            print(f"{player_name}, you have chosen the mysterious cave.")
            result = cave_path()
            break
        else:
            print("Invalid choice. Please choose 1 or 2.")

    if result == "win":
        print(f"\nCongratulations, {player_name}! You found the legendary treasure and won!")
    else:
        print(f"\nGame over, {player_name}. Your adventure has ended.")

    return result


def forest_path():
    # This function describes the player's choices in the forest.
    print("\nYou enter a dark, mysterious forest.")

    while True:
        print("What would you like to do?")
        print("1. Follow the river.")
        print("2. Climb a tree.")

        forest_choice = input("Enter 1 or 2: ")

        if forest_choice == "1":
            print("Following the river leads you to an old stone with a clue.")
            print("You follow the clue and find the legendary treasure!")
            return "win"
        elif forest_choice == "2":
            print("Climbing the tree helps you spot a route toward the cave.")
            return "cave"
        else:
            print("Invalid choice. Please choose 1 or 2.")


def cave_path():
    # This function describes the player's choices in the cave.
    print("\nYou enter a mysterious, dark cave while searching for the legenīdary treasure.")
    print("The cave is dark, and you hear strange sounds.")

    while True:
        print("\nWhat would you like to do?")
        print("1. Light a torch.")
        print("2. Proceed in the dark.")

        cave_choice = input("Enter your choice (1 or 2): ")

        if cave_choice == "1":
            print("You light your torch and illuminate a safe passage.")
            print("You discover a clue and find the legendary treasure!")
            return "win"
        elif cave_choice == "2":
            print("You move forward in complete darkness and lose your way.")
            print("Your adventure ends in failure!")
            return "lose"
        else:
            print("Invalid choice. Please select 1 or 2.")


def play_game():
    # This function runs rounds and asks whether the player wants to restart.
    while True:
        start_game()

        while True:
            replay_choice = input("\nWould you like to play again? (Y/N): ").strip().lower()

            if replay_choice in ("y", "yes"):
                break
            elif replay_choice in ("n", "no"):
                print("Thanks for playing!")
                return
            else:
                print("Invalid response. Please enter Y, N, yes, or no.")


play_game()

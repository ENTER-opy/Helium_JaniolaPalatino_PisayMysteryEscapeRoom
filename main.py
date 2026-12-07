
from game_system import view_progress
from game_system import view_attempts
from game_system import solve_current_puzzle


def main():
    print("===================================")
    print("     PISAY MYSTERY ESCAPE ROOM")
    print("===================================")

    while True:
        print("\n===== MAIN MENU =====")
        print("1. View Progress")
        print("2. Solve Current Puzzle")
        print("3. View Attempts")
        print("4. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            view_progress()

        elif choice == "2":
            solve_current_puzzle()

        elif choice == "3":
            view_attempts()

        elif choice == "4":
            print("\nThank you for playing!")
            print("Exiting the game...")
            break

        else:
            print("Invalid choice. Please select 1-4.")


if __name__ == "__main__":
    main()

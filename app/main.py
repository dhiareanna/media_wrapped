from logs import view_logs
def show_menu():
    print("\n--- Media Tracker ---")
    print("1. View all logs")
    print("2. Exit")
def main():
    while True:
        show_menu()
        choice = input("Enter choice: ")
        if choice == "1":
            view_logs()
        elif choice == "2":
            print("Bye")
            break
        else:
            print("Invalid choice")
main()
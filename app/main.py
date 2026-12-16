from logs import view_logs, add_item, add_log
from stats import wrapped
def show_menu():
    print("\n--- Media Tracker ---")
    print("1. View all logs")
    print("2. Add a new item")
    print("3. Log a finish")
    print("4. Generate Wrapped")
    print("5. Exit")
def main():
    while True:
        show_menu()
        choice = input("Enter choice: ")
        if choice == "1":
            view_logs()
        elif choice == "2":
            add_item()
        elif choice == "3":
            add_log()
        elif choice == "4":
            wrapped()
        elif choice == "5":
            print("Bye")
            break
        else:
            print("Invalid choice")
main()
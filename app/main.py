from logs import view_logs, add_item, add_log
from manage import edit_log, delete_log
from search import search_item, filter_logs
from stats import wrapped
def show_menu():
    print("\n--- Media Tracker ---")
    print("1. View all logs")
    print("2. Add a new item")
    print("3. Log a finish")
    print("4. Edit a log")
    print("5. Delete a log")
    print("6. Search an item")
    print("7. Filter logs")
    print("8. Generate Wrapped")
    print("9. Exit")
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
            edit_log()
        elif choice == "5":
            delete_log()
        elif choice == "6":
            search_item()
        elif choice == "7":
            filter_logs()
        elif choice == "8":
            wrapped()
        elif choice == "9":
            print("Bye")
            break
        else:
            print("Invalid choice")
main()
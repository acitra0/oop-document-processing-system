def display_choices():
    print(
        "===== DOCUMENT PROCESSOR =====",
        "",
        "1. Load Document",
        "2. View Loaded Documents",
        "3. View Document Contents",
        "4. Analyze Document",
        "5. Search Documents",
        "6. Remove Document",
        "7. Export Analysis Report",
        "8. Exit",
        sep="\n"
    )

def get_choice():
    # Ask the user to enter a menu option.
    # Convert the input into an integer.
    try:
        choice = int(input("Enter your choice: "))
        print("")

    # Handle inputs that cannot be converted into integers.
    except ValueError:
        print("Invalid input.")
        return

    # Only allow menu options from 1 through 7.
    if not 1 <= choice <= 7:
        print("Invalid choice.")
        return

    # Return the validated menu choice to the calling function.
    return choice

def handle_choice(choice):
    actions = {
        1: load_doc,
        2: view_loaded_docs,
        3: view_doc_contents,
        4: analyze_doc,
        5: search_docs,
        6: remove_doc,
        7: export_analysis_report,
    }

    actions[choice]()

def main():
    while True:
        display_choices()

        choice = get_choice()
        
        if choice == 8:
            break
        elif choice is None:
            continue

        handle_choice(choice)

    print("Goodbye!")

if __name__ == "__main__":
    main()
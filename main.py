from loaders import TextLoader, JSONLoader
from pathlib import Path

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
    if not 1 <= choice <= 8:
        print("Invalid choice.")
        return

    # Return the validated menu choice to the calling function.
    return choice

def load_doc(documents):
    file_path = input("Enter file path: ").strip()
    if file_path == "":
        print("File path can't be empty")
        return

    try:
        file_path = Path(file_path).resolve()
    except OSError as error:
        print(f"Unable to read file: {error}")
        return

    if not file_path.is_file():
        print("Path does not exist or is not a file.")
        return

    for doc in documents.values():
        if doc.path == file_path:
            print("Error: Document already has been loaded. ")
            return

    loaders = {
        ".txt": TextLoader(),
        ".json": JSONLoader()
    }

    loader = loaders.get(file_path.suffix.lower())

    if loader is None:
        print("Unsupported document type.")
        return

    try:
        document = loader.load(file_path)
    except FileNotFoundError:
        print("File was deleted before it could be read.")
        return
    except PermissionError:
        print("Insufficient permission to read the file.")
        return
    except UnicodeDecodeError:
        print("File cannot be decoded using UTF-8.")
        return
    except json.JSONDecodeError:
        print("Malformed JSON.")
        return
    except ValueError as error:
        print(error)
        return
    except OSError:
        print("Other operating system or file-related errors.")
        return

    documents[document.id] = document
    print(f"ID {document.id}: {document.title} was successfully loaded.")

def view_loaded_docs(documents):
    if not documents:
        print("No documents loaded.")
        return

    print("===== LOADED DOCUMENTS =====")
    print(f"{'ID':<5}{'Title':<20}{'Type':<8}{'Words':<5}")
    print("-" * 50)
    for doc in documents.values():
        print(f"{doc.id:<5}{doc.title:<20}{doc.file_type.upper():<8}{len(doc.content.split()):<5}")

def view_doc_contents(documents):
    try:
        doc_id = int(input("Enter document ID: "))
    except ValueError:
        print("Document ID has to be a valid integer.")
        return
    
    if doc_id not in documents:
        print("Document ID does not exist.")
        return
    document = documents[doc_id]
    print(
        "===== DOCUMENT CONTENT =====",
        "",
        f"Title: {document.title}",
        f"File Type: {document.file_type.capitalize()}",
        "",
        f"{document.content}"
        "",
        "============================",
        sep="\n"
    )

def handle_choice(choice, documents):
    actions = {
        1: load_doc,
        2: view_loaded_docs,
        3: view_doc_contents,
        #4: analyze_doc,
        #5: search_docs,
        #6: remove_doc,
        #7: export_analysis_report,
    }

    actions[choice](documents)

def main():
    documents = {}

    while True:
        display_choices()

        choice = get_choice()
        
        if choice == 8:
            break
        elif choice is None:
            continue

        handle_choice(choice, documents)

    print("Goodbye!")

if __name__ == "__main__":
    main()
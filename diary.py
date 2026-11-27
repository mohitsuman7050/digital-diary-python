
def add_note():
    date = input("Enter date (YYYY-MM-DD): ").strip()

    # Validate date
    try:
        from datetime import datetime
        datetime.strptime(date, "%Y-%m-%d")
    except ValueError:
        print("Invalid date. Use YYYY-MM-DD.")
        return

    text = input("Enter your note: ").strip()

    if text == "":
        print("Note text cannot be empty.")
        return

    with open("diary.txt", "a") as file:
        file.write(date + "|" + text + "\n")

    print("Note saved.")


def view_notes():
    with open("diary.txt", "a+") as file:
        file.seek(0)
        notes = file.readlines()

    if len(notes) == 0:
        print("No notes found. Your diary is empty.")
        return

    print("\nYour Notes:")
    for i, note in enumerate(notes, 1):
        date, text = note.strip().split("|", 1)
        print(i, "|", date, "|", text)


def search_notes():
    keyword = input("Enter keyword to search: ").strip().lower()

    if keyword == "":
        print("Enter a keyword.")
        return

    with open("diary.txt", "a+") as file:
        file.seek(0)
        notes = file.readlines()

    found = 0

    for i, note in enumerate(notes, 1):
        date, text = note.strip().split("|", 1)

        if keyword in text.lower():
            print(i, "|", date, "|", text)
            found += 1

    if found == 0:
        print("No matching notes found.")


def delete_note():
    with open("diary.txt", "a+") as file:
        file.seek(0)
        notes = file.readlines()

    if len(notes) == 0:
        print("No notes found.")
        return

    view_notes()

    try:
        number = int(input("Enter note number to delete: "))

        if number < 1 or number > len(notes):
            print("Note number not found.")
            return

        notes.pop(number - 1)

        with open("diary.txt", "w") as file:
            file.writelines(notes)

        print("Note deleted. Notes left:", len(notes))

    except ValueError:
        print("Please enter a valid number.")


# Main Menu
while True:
    print("\n===== DIGITAL DIARY / NOTES MANAGER =====")
    print("1. Add Note")
    print("2. View All Notes")
    print("3. Search Notes")
    print("4. Delete Note")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_note()

    elif choice == "2":
        view_notes()

    elif choice == "3":
        search_notes()

    elif choice == "4":
        delete_note()

    elif choice == "5":
        print("Thank you for using Digital Diary!")
        break

    else:
        print("Invalid choice. Please try again.")

# Name: Nirav prajapati
# En. No: 231133116047
# Used: Python
'''
Logic: 

This project is a console-based, menu-driven management system implemented using Python and object-oriented programming principles. The program starts with user authentication, where the entered username and password are validated against data stored in a file to ensure secure access. After successful login, control is transferred to a menu system that repeatedly displays options and executes user-selected operations using conditional statements. The core data is represented using a Record class, while all operations such as adding, viewing, searching, deleting, and sorting records are handled by the RecordManager class, ensuring proper encapsulation and modularity. Data persistence is achieved through file handling, where records are read from a text file at program start and written back after every modification. Logical deletion is implemented using an active flag instead of physically removing data, which preserves record history. Linear search is used to find records by name, and bubble sort is applied to sort records alphabetically. Loops are used for menu repetition, searching, and sorting, while string handling is used to process file data. Overall, the program follows a structured and modular approach that fulfills all functional requirements while maintaining clean and readable code.


'''



import os

DATA_FILE = "data.txt"
USER_FILE = "users.txt"


def pause():
    input("\nPress Enter to continue...")


def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")


# ---------------- Authentication Module ----------------
class Auth:
    def __init__(self):
        if not os.path.exists(USER_FILE):
            with open(USER_FILE, "w") as f:
                f.write("admin,admin\n")

    def login(self):
        print("=== LOGIN ===")
        username = input("Username: ")
        password = input("Password: ")

        with open(USER_FILE, "r") as f:
            for line in f:
                u, p = line.strip().split(",")
                if u == username and p == password:
                    return True
        return False


# ---------------- Record Module ----------------
class Record:
    def __init__(self, record_id, name, value, active):
        self.record_id = record_id
        self.name = name
        self.value = value
        self.active = active


# ---------------- Record Manager Module ----------------
class RecordManager:
    # 🔒 SAFETY: class-level attribute
    records = []

    def __init__(self):
        # 🔒 SAFETY: force instance attribute
        self.records = []
        self.load_records()

    def load_records(self):
        if not os.path.exists(DATA_FILE):
            open(DATA_FILE, "w").close()

        with open(DATA_FILE, "r") as f:
            for line in f:
                if line.strip():
                    parts = line.strip().split(",")
                    self.records.append(
                        Record(
                            int(parts[0]),
                            parts[1],
                            parts[2],
                            parts[3] == "True"
                        )
                    )

    def save_records(self):
        with open(DATA_FILE, "w") as f:
            for r in self.records:
                f.write(f"{r.record_id},{r.name},{r.value},{r.active}\n")

    def add_record(self):
        record_id = len(self.records) + 1
        name = input("Enter name: ")
        value = input("Enter value: ")
        self.records.append(Record(record_id, name, value, True))
        self.save_records()
        print("Record added successfully.")

    def view_records(self):
        print("\nID\tName\tValue")
        print("-----------------------")
        found = False
        for r in self.records:
            if r.active:
                print(f"{r.record_id}\t{r.name}\t{r.value}")
                found = True
        if not found:
            print("No active records found.")

    def search_record(self):
        key = input("Enter name to search: ").lower()
        for r in self.records:
            if r.active and r.name.lower() == key:
                print(f"Found: {r.record_id}, {r.name}, {r.value}")
                return
        print("Record not found.")

    def delete_record(self):
        try:
            rid = int(input("Enter ID to delete: "))
        except:
            print("Invalid ID.")
            return

        for r in self.records:
            if r.record_id == rid and r.active:
                r.active = False
                self.save_records()
                print("Record logically deleted.")
                return
        print("Record not found.")

    def sort_records(self):
        n = len(self.records)
        for i in range(n):
            for j in range(0, n - i - 1):
                if self.records[j].name.lower() > self.records[j + 1].name.lower():
                    self.records[j], self.records[j + 1] = self.records[j + 1], self.records[j]
        self.save_records()
        print("Records sorted.")


# ---------------- Menu Creations ----------------
def show_menu(manager):
    while True:
        clear_screen()
        print("===== MAIN MENU =====")
        print("1. Add Record")
        print("2. View Records")
        print("3. Search Record")
        print("4. Delete Record")
        print("5. Sort Records")
        print("0. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            manager.add_record()
            pause()
        elif choice == "2":
            manager.view_records()
            pause()
        elif choice == "3":
            manager.search_record()
            pause()
        elif choice == "4":
            manager.delete_record()
            pause()
        elif choice == "5":
            manager.sort_records()
            pause()
        elif choice == "0":
            print("Goodbye!")
            break
        else:
            print("Invalid choice.")
            pause()


# ---------------- Main Function----------------
def main():
    clear_screen()
    auth = Auth()

    if auth.login():
        manager = RecordManager()
        show_menu(manager)
    else:
        print("Login failed.")

# Inilization of Main 
main()

import json
import os
from datetime import datetime 

#-----------main page------------


# ---------- Save and load ----------
def load_data():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return {"menu": {}, "bills": []}


def save_data(data):
# Write to a temporary file first, so a crash cannot damage the old data
    temp_file = DATA_FILE + ".tmp"
    with open(temp_file, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)
    os.replace(temp_file, DATA_FILE)


def main():
    action = {
        "1":add_dish,
        "2":show_menu,
        "3":create_bill,
        "4":update_dish,
        "5":remove_dish,
        "6":today_sales,
    }
    while True:
        print("\n===== RESTAURANT BILLING SYSTEM =====")
        print("1. Add dish\n2. Show menu\n3. New bill\n4. Update dish")
        print("5. Remove dish\n6. Today's sales\n7. Exit")
        choice = input("Choose (1-7): ").strip()
        if choice == "7":
            print("Thank you!")
            break
        if choice in actions:
            actions[choice](data)
        else:
            print("Wrong choice.")

if __name__ == "__main__":
    main()
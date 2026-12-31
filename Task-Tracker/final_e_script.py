from time import sleep
from pathlib import Path
import random
import datetime
import json

"""
Program creates a list via user input, randomizes the contents 
of the list and returns a string that gives the user a item to focus on for the week
"""

# Global Variables
DATA_FILE: Path = Path("/home/eric-bello/Desktop/emotional_work_list.json")

# Functions

# Load List
def load_list(path: Path = DATA_FILE)-> list[str]:
    try:
        with path.open("r", encoding="utf-8") as f:
            data = json.load(f)

    except FileNotFoundError:
        return []

    except json.JSONDecodeError:
        print(f"Encoding error. {path} not found. Returning empty list")
        pause()
        return []
    
    if not isinstance(data, list) or not all(isinstance(x, str) for x in data):
        print(f"{path} contains unexpected content. Returning new list")
        pause()
        return []

    return data

# Save List
def save_list(items: list[str], path: Path = DATA_FILE) -> None:
    with path.open("w", encoding="utf-8") as f:
        json.dump(items, f, indent=2, ensure_ascii=False)

# Pause
def pause(seconds: float = 0.5):
    sleep(seconds)

# Add item
def add_item(L:list[str]) -> None:
    print("You've decided to add an item to the list")
    pause()

    while True:
        user_add: str = input("Type the item you want to add here: ").strip()
        print(f"You want to add {user_add} to the list")
        pause()

        try:
            add_continue: int = int(input("Is this correct? (1 for yes, 2 for no): "))
        except ValueError:
            print("Invalid input. Try again.")
            pause()
            continue

        if add_continue == 1:
            L.append(user_add)
            print(f"You've added {user_add} to the list")
            pause()
            break

        elif add_continue == 2:
            print("Retype your input again.")
            pause()
            continue

        else:
            print("Invalid input. Try again.")
            pause()
            continue
        
# Remove Item
def remove_item(L:list[str]) -> None:
    print("You've chosen to remove an item from the list")
    pause()
    while True:

        # Printing Options
        for index, item in enumerate(L): 
            print(f"{index+1}. {item}\n")
            pause()

        # User Choice
        try:
            user_remove: int = int(input("Enter the number of the item you want to remove: "))
        except ValueError:
            print("Invalid input. Try again.")
            pause()
            continue
        
        # Avoid index error
        if not(1 <= user_remove <= len(L)):
            print("Choice out of range. Try again")
            continue
        
        # Assigning item for cosmetic
        user_item = L[user_remove - 1]

        # User continue
        print(f"You've chosen to remove {user_remove}. {user_item} from the list.")
        pause()

        try:
            remove_continue: int = int(input("Is that correct? (1 for yes, 2 for no): "))
        except ValueError:
            print("Invalid input. Try again")
            pause()
            continue

        # Yes
        if remove_continue == 1:
            L.pop(user_remove - 1) 
            print(f"{user_remove}. {user_item} was removed from the list")
            pause()
            break

        # No
        elif remove_continue == 2:
            print("Retype your input again.")
            pause()
            continue

        else:
            print("Invalid input. Try again.")
            pause()
            continue

# Delete Content
def delete_content(L:list[str]) -> None:
    print("You've chosen to delete the contents of the list")
    pause()

    while True:
        try:
            user_delete: int = int(input("Is that correct? (1 for yes, 2 for no): "))
        except ValueError:
            print("Invalid input. Try again")
            continue

        if user_delete == 1:
            L.clear()
            print("The content of the list have been deleted. Returning to menu.")
            pause()
            break

        elif user_delete == 2:
            print("Process canceled. Returning to menu")
            pause()
            break
            
# Random Item Choice
def item_roulette(L:list[str]) -> str | None:

    # If list is empty
    if len(L) < 1:
        print("List is empty. Process canceled")
        pause()
        return

    # Process
    else:
        weekly_focus: str = random.choice(L)
        print(f"Your focus for the week of {datetime.date.today()} is {weekly_focus}")
        pause()
        return weekly_focus

# Main
def main()-> None:

    # Opening
    print("Welcome to the Task Manager Program.")
    pause()
    print("This program was made to help you focus on a specific aspect of your life.")
    pause()
    print("Checking contents of the list...")
    pause()

    # Load list
    item_list: list[str] = load_list()
    
    # If list is too short
    while len(item_list) < 3:
        print(f"Item count: {len(item_list)}")
        pause()
        print("List doesn't contain enough items. Items must be added in order to continue")
        pause()

        # List Question
        try:
            main_add: int = int(input("Would you like to add items to the list? (1 for yes, 2 for no): "))
        except ValueError:
            print("Invalid input. Try Again")
            pause()
            continue
        
        # Yes
        if main_add == 1:
            add_item(item_list)

        # No
        elif main_add == 2:
            print("Program cannot run without sufficient items in the list. ")
            pause()
            print("Goodbye.")
            pause()
            return
        
    
    # Current contents of the list
    print("Displaying Contents of the list: ")
    pause()
    for index, item in enumerate(item_list): 
        print(f"{index+1}. {item}\n")
        pause()

    # User edit
    while True:

        # User Question
        try:
            user_edit: int = int(input("Would you like to edit the contents of the list? (1 for yes, 2 for no): "))

        except ValueError:
            print("Invalid input.")
            continue

        # Yes - edit
        if user_edit == 1:

            # Edit Loop
            print("You've chosen to edit your list.")
            print("Edit Options:\n 1. Add an item\n 2. Remove an item\n 3. Delete the contents of the list\n 4. None\n ")
            pause()
            
            # Edit Input
            try:
                user_choice: int = int(input("Enter choice here: "))
            except ValueError:
                print("Invalid input. Try again")
                continue

            # Add
            if user_choice == 1:
                add_item(item_list)

            # Remove
            elif user_choice == 2:
                remove_item(item_list)

            # Delete Contents
            elif user_choice == 3:
                delete_content(item_list)

            # None
            elif user_choice == 4:
                print("No option was selected")
                pause()
            
            else:
                print("Invalid input. Try again")
                continue

            # Continue input
            try:
                user_continue: int = int(input("Would you like to continue making edits to the list? (1 for yes, 2 for no): "))
            except ValueError:
                print("Invalid input. Sending you back to the options menu")
                pause()
                continue
            
            # Yes - continue
            if user_continue == 1:
                print("Bring you back the options menus")
                pause()
                continue
            
            # No - continue
            elif user_continue == 2:
                print("Edits completed. Proceeding to Item Roulette")
                pause()
                break
                
        # No - edit
        else:
            print("You've chosen to not edit the contents of your list")
            pause()
            break

    item_roulette(item_list)

# Execution
if __name__ == "__main__":
    main()
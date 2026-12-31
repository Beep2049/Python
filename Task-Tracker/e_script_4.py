import datetime
import time
import random
import json
from pathlib import Path

DATA_FILE: Path = Path("")
message_delay: None = time.sleep(0.5)

def load_list(path: Path = DATA_FILE)-> list[str]:
    try:
        with path.open("r", encoding="utf-8") as f:
            data = json.load(fp=f)
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        print(f"Warning: {path} is corrupt. Starting with an empty list.")
        message_delay
        return []
    if not isinstance(data, list) or not all(isinstance(x, str) for x in data):
        print(f"Warning: {path} has unexpected content. Starting fresh.")
        message_delay
        return []
    return data

def save_items(items: list[str], path: Path = DATA_FILE) -> None:
    with path.open("w", encoding="utf-8") as f:
        json.dump(items, f, indent=2, ensure_ascii=False)

def add_item(item_list:list[str])-> list[str]:
    print("You've chosen to add an item to the list")
    message_delay

    # Add Loop
    while True:
        
        print("Your current list: ")
        message_delay
        for index, item in enumerate(item_list): 
            print(f"{index}. {item}" )
            message_delay
        
        # User item
        user_item: str = input("Type the item you want to add here: ").strip()
        print(f"You want to add: \n{user_item}")
        message_delay

        # User check
        try:
            user_add: int = int(input("Is that correct? (1 for yes, 2 for no): "))
            message_delay
            
        # Invalid Input
        except ValueError:
            print("Invalid input")
            message_delay
            continue

        # Yes
        if user_add == 1:
            item_list.append(user_item)
            print(f"You added {user_item} to the list")
            message_delay
            break

        # No
        elif user_add == 2:
            print("Remove function canceled. Returning to menu..")
            message_delay
            break
            
    return item_list
    
def remove_item(item_list:list[str])-> list[str]:
    print("You've chosen to remove an item from the list")
    message_delay

    # Remove Loop
    while True:

        print("Your current list: ")
        for index, item in enumerate(item_list): 
            print(f"{index}. {item}\n")
            message_delay
        
        # Item choice
        try:
            user_remove: int = int(input("Which item would you like to remove?: "))
        except ValueError:
            print("Invalid Input")
            message_delay
            continue

        # Index check
        user_item: str = item_list[user_remove]
        print(f"You've chosen to remove {user_remove}. {user_item}")
        message_delay

        # Confirmation   
        try:
            remove_continue:int = int(input("Is that correct? (1 for yes, 2 for no): "))
            message_delay
        except ValueError:
            print("Invalid Input. Try Again")
            message_delay
            continue

        # Yes
        if remove_continue == 1:
            item_list.pop(user_remove)
            print(f"{user_remove}, {user_item} has been removed from the list")
            message_delay
            break

        # No
        elif remove_continue == 2:
            print("Remove function canceled. Returning to menu...")
            message_delay
            break
            
        # User input doesn't match
        else:
            print("Your choice does not match any index on the list. Try Again")
            message_delay
            continue
        

    return item_list

def delete_list(item_list:list[str]) -> list[str]:

    # Delete Loop
    while True:
        print("You've chosen to delete the contents of the list")
        message_delay

        try:
            user_delete: int = int(input("Is that correct? (1 for yes, 2 for no): "))
        
        # Invalid input
        except ValueError:
            print("Invalid input. Try Again.")
            message_delay
            continue

        # Yes
        if user_delete == 1:
            item_list.clear()
            print("The list has been cleared. Returning to menu.")
            message_delay
            break

        # No
        elif user_delete == 2:
            print("Delete function canceled. Returning to menu")
            message_delay
            break

    return item_list

def item_roulette(item_list:list[str]) -> str | None:

    # If list is empty
    if len(item_list) == 0:
        print("List is empty. No item chosen.")
        message_delay
        return

    # Run
    else:
        weekly_focus: str = random.choice(item_list)
        print(f"Your focus for the week of {datetime.date.today()} is {weekly_focus}")
        message_delay
        return weekly_focus

def main() -> None:
    item_list: list[str] = load_list()
    print("Welcome to the Emotional Task Manager")
    message_delay
    print("This program was created to help you manage your emotional growth")
    message_delay
    print("Checking for list...")
    message_delay
    
    
    # If list has less than 3 items
    while len(item_list) < 3:
        print(f"Item count: {len(item_list)}")
        message_delay

        print("Item count not sufficient to run program")
        message_delay

        try:
            main_add: int = int(input("Would you like to add an item to the list? (1 for yes, 2 for no): "))

        except ValueError:
            print("Invalid input")
            message_delay
            continue

        if main_add == 1:
            add_item(item_list=item_list)
            save_items(item_list)

        elif main_add == 2:
            print("Program cannot run without items in the list. Shutting down")
            message_delay
            return

    # Menu
    print("Printing list contents: ")
    for index, item in enumerate(item_list): 
        print(f"{index}. {item}\n")
        message_delay

    # Edit Loop
    while True:
        try:
            user_edit: int = int(input("Would you like to edit the contents of the list? (1 for yes, 2 for no): "))

        # Invalid input
        except ValueError:
            print("Invalid input. Try Again")
            message_delay
            continue

        # Yes to edit
        if user_edit == 1:
        
            print("You've chosen to edit the contents of the list")
            message_delay
            print("Options: \n1 to Add an item\n 2 to Delete an item\n 3 for Deleting the contents of the list\n")
            message_delay
            user_mod: int = int(input("Enter choice here: "))

            # Add item
            if user_mod == 1:
                add_item(item_list=item_list)
                save_items(item_list)
                continue

            # Remove Item
            elif user_mod == 2:
                remove_item(item_list=item_list)
                save_items(item_list)
                continue

            # Delete Item
            elif user_mod == 3:
                delete_list(item_list=item_list)
                save_items(item_list)
                continue

            # Invalid input
            else:
                print("Invalid input. Try again")
                message_delay
                continue
            
        # No to edit
        elif user_edit == 2:
            print("You've chosen not to edit the list")
            message_delay
            break


     # Item Roulette   
    item_roulette(item_list=item_list)
    return

# Run Script
if __name__ == "__main__":
    main()


        
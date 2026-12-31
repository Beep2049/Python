import time
import datetime
import random

"""This program helps the user manage items by giving them the option
to add and remove items as well as delete the contents of the list
Then, when the user agrees to the changes, randomly picks an item as a focus
for the user. The list is then stored locally for future modification"""

# Bugs/To-Fix
    # Implement persistant memory
    # Over-Engineering issues(Unnecessary Class, unneeded variables, over scripting etc.)
    # Syntax bugs
    # Dead state variables(flags)

class EmotionalWorkProgram():
    def __init__(self) -> None:

        # Global Variables
        self.e_list: list[str] = []
        self.e_flag: bool = True
        self.con_flag: bool = True
        self.user_input: int 
        self.user_edit: int
        self.user_continue: int
        self.delay: None = time.sleep(1)
      
# Add Function
    def add_item(self):

        # Print List
        print("You've chosen to add an item to the list.")
        self.delay
        print("Your current list: ")
        self.delay
        for index, item in enumerate(self.e_list): print(f"{index}. {item}")

        # Loop
        while self.e_flag:

            #Input Check
            try:
                add_input: str = input("Enter your new item here: ").strip().lower()
            except ValueError:
                print("Invalid input, try again...")
                self.delay
                continue
            
            # Confirmation
            print(f"You want to add {add_input}. Is that correct?")
            self.delay
            add_confirm: int = int(input("1 for yes, 2 for no: "))


            # Execution


            # Yes for add
            if add_confirm == 1:
                self.e_list.append(add_input)
                print(f"{add_input} was added to the list.")
                self.delay
                break

            # Yes for remove
            elif add_confirm == 2:
                print("Retype your input again..")
                self.delay
                continue
                
            # Invalid Input
            else:
                print("Invalid input. Try Again")
                self.delay
                continue
    
        return

# Remove Function
    def remove_item(self):
        
        # Print list
        print("You've chosen to remove an item to the list.")
        self.delay
        print("Your current list: ")
        for index, item in enumerate(self.e_list): print(f"{index}. {item}")

        # Loop 
        while self.e_flag:
            print("What item do you want to remove?")
            self.delay

            # Input check
            try:
                remove_input: int = int(input("Enter the number of the item here: "))

            except ValueError:
                print("Invalid input. Try again...")
                self.delay
                continue
            
            # Execute
            for index, item in enumerate(self.e_list):
                if remove_input == index:
                    print(f"You've chosen {index}. {item} to remove. Is that correct?")
                    remove_confirm: int = int(input("1 for yes, 2 for no: "))
                    self.delay

                    # Yes for remove
                    if remove_confirm == 1:
                        self.e_list.pop(index)
                        print(f"You removed {index}. {item} from the list")
                        self.delay
                        break

                    # No for remove
                    elif remove_confirm == 2: 
                        print("Redo your choice again...")
                        self.delay
                        continue
                    
                    # Invalid input
                    else:
                        print("Invalid input, try again ...")
                        self.delay
                        continue
                else:
                    print(f"{remove_input} does not match any item in the list. Try again")
                    continue

        return

# Delete Function
    def delete_list(self):

        # Print List
        print("You've chosen to delete the entire contents of the list.")
        self.delay
        print("Your current list: ")
        for index, item in enumerate(self.e_list): print(f"{index}. {item}")

        # Loop
        while self.e_flag:
            
            # Input check
            try:
                delete_input: int = int(input("Is that correct? (1 for yes, 2 for no): "))
                
            except ValueError:
                print("Invalid input. Try again...")
                self.delay
                continue

            # Yes to delete
            if delete_input == 1:
                self.e_list.clear()
                print("The contents of the list has been deleted.")
                self.delay
                break

            # Yes to delete
            elif delete_input == 2:
                print("The contents of the list have been unaltered.")
                self.delay
                break

            else:
                print("Invalid input. Try again...")
                self.delay
                continue

        return

# Randomizer
    def roulette(self) -> None:
        if len(self.e_list) == 0:
            print("The list is empty. No focus chosen.")
            return

        e_focus: str = random.choice(seq=self.e_list)
        print(f"Your focus for the week of {datetime.date.today()} is {e_focus}")
        self.delay
        return

# Main
    def main(self):

        # Intro
        print("Welcome to the Emotional Work Script")
        self.delay
        print(f"Today is {datetime.date.today()}")
        self.delay
        
        # Loop
        while self.e_flag:
            print("Before you find your area of focus for the week\n would you like to edit your list?")
            self.delay
            
            # User Check
            try:
                self.user_input = int(input("1 for Yes | 2 for No: "))
            except ValueError:
                print("Invalid input. Try Again...")
                self.delay
                continue
            
            # Yes edit
            if self.user_input == 1:
                while self.con_flag:
                    print("You've chosen to edit the contents of the list")
                    self.delay
                    print("How would you like to edit the list?")
                    self.delay
                    self.user_edit = int(input("1 for Add an item.\n 2. for Removing an item.\n 3. for Deleting the the contents of the list"))

                    # Add item function
                    if self.user_edit == 1:
                        self.add_item()

                    # Remove item function
                    elif self.user_edit == 2:
                        self.remove_item()

                    # Delete list function
                    elif self.user_edit == 3:
                        self.delete_list()

                    # Invalid input check
                    else:
                        print("Invalid input. Returning to options menu")
                        self.delay
                        continue
                
                    # Continue to edit check
                    print("Would you like to continue to add to the list? ")
                    self.delay
                    self.user_continue = int(input("1 for yes, 2 for no"))

                    # Yes to continue
                    if self.user_continue == 1:
                        print("You chose to continue to edit the list. Returning to options menu")
                        self.delay
                        continue

                    # No to continue
                    elif self.user_continue == 2:
                        print("You've chosen to stop editing the list.")
                        self.delay
                        break

                    # Invalid Input
                    else:
                        print("Invalid input. Returning to options menu.")
                        self.delay
                        continue
                    
            
            # No to edit
            elif self.user_input == 2:
                print("You'v chosen not to edit your list.")
                self.delay
                print("Continuing with the program...")
                self.delay
                break

        # Roulette Function
        self.roulette()
                
if __name__ == "__main__":
    EmotionalWorkProgram().main()


        
        


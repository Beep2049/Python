import time
import random
import datetime

class EmotionalWorkScript:
    def __init__(self) -> None:
        self.e_list: list[str] = []
        self.e_focus: str # bug #
        self.user_input: str
        self.user_continue: str
        self.mutate_input: str
        self.mutate_continue: str
        
    
    # Add item to list
    def add_item(self) -> list[str]: #logic error #
        while True:
            user_add: str = input("Type your new item here: ").strip()
            print(f"{user_add}\n Is the item you want to add to the list?\n 1 for yes,\n 2 for no\n")
            user_continue: str =  input("Enter your choice here: ")
            if user_continue == "1":
                self.e_list.append(user_add)
                print(f"{user_add} was added to your list")
                break

            elif user_continue == "2":
                print("Prepare to retype your input")
                continue
        return self.e_list
        

    # Remove item from list
    def remove_item(self) -> list[str]: # logic error #
        user_remove_content: str
        while True:
            print(f" {index}.{item}" for index, item in enumerate[str](self.e_list)) # bug # # logic error #
            print("Which item would you like to delete?\n")
            user_remove_index: int = int(input("Enter your choice here: "))
            for r_index, r_item in enumerate[str](self.e_list):
                if user_remove_index == r_index: # logic error #
                    user_remove_content: str = r_item
            if user_remove_index != int: # bug #
                print("Incorrect input. Try again")
                continue
            else:
                self.e_list.pop(user_remove_index)
                print(f"{user_remove_index}.{user_remove_content} has been deleted from the list")
                break

        return self.e_list


    # Delete list contents
    def delete_content(self)-> list[str]: # logic error #
        print("Are you sure you want to delete all the contents of the list?\n 1 for yes,\n 2 for no.\n")
        while True:
            user_delete: str = input("Enter your choice here: ")
            if user_delete == "1":
                self.e_list.clear()
                print("List has been cleared of items")
                break
            elif user_delete == "2":
                print("List contents have remained the same")
                break
        return self.e_list


    # Roulette
    def e_roulette(self)-> str:
        self.e_focus: str = random.choice(seq=self.e_list)
        print(f"Your focus for the week of {datetime.date.today} is:\n {self.e_focus}")
        return self.e_focus


    # Main Execution
    def execute_script(self) -> None:
        
        print("Welcome to the Emotional Work Script")
        print("This script is suppose to help you focus on one emotional aspect to work on during the week")
        print("Let's get started!")

        print(", ".join(self.e_list))

        print("Would you like to change the contents of the list?\n 1 for yes,\n 2 for no.\n")
        self.user_input = input("Enter your choice here").strip()

        # Yes
        if self.user_input == "1":
            while True:
                print("Options to mutate: 1 for Add, 2 for Remove, or  3 for Delete Contents")
                self.mutate_input = input("Enter your choice here: ").strip()
                if self.mutate_input == "1":
                    print("You chose to ADD an Item to the list")
                    self.add_item()

                elif self.mutate_input == "2":
                    print("You chose to REMOVE an item from the list")
                    self.remove_item()

                elif self.mutate_input == "3":
                    print("You chose to DELETE the contents of the list")
                    self.delete_content()
                    
                print("Continue to change the items in the list?\n 1 for yes,\n 2 for no. \n")
                self.mutate_continue = input("Enter your choice here: ").strip()
                if self.mutate_continue == "1":
                    print("Continuing to modify items on the list") 
                    continue
                else:
                    print("Modification of list completed")
                    break
         # No       
        elif self.user_input == "2":
            print("Continuing to Emotional Worl Roulette...")
        
        # logic error #(no else for bad input)
        #else:
            
        
        self.e_roulette()

# logic error # no storage persistence
# logic error # list starts empty
# logic error # better variable naming
        
                
                
                

        
        
    
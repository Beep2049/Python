# Emotional Work Script

class EmotionalWorkScript:
    def __init__(self) -> None:
        self.e_mutate: bool = True
        self.e_list: list[str] = []
        self.e_focus: str = ""

    def e_mutation(self)-> list[str]:

        """
        Takes a list (either empty or stored locally) and the user can chooses to either
        modify its contents or leave it intact. Returns a list
        """

        action_protocol: bool = True

        print("Welcom to the Emotional Work Script")
        print("This script is for helping you manage what to work on emotionally this week")
        print("Lets get started!")

        while self.e_mutate:
            user_check: int = int(input("Would you like make any changes to your set of items?\n (1 for yes, 2 for no): "))

            # Yes
            if user_check == 1:

                # Action loop
                while action_protocol:
                    print("What action would you like to do?\n 1 for add an item\n, 2 for removing an item,\n, 3 for deleting the contents of the list\n")
                    user_input: int = int(input("Enter choice here: ").strip())

                    # Add
                    if user_input == 1:
                        one_input: str = input("Enter Your new item: ")
                        one_continue: int = int(input(f"You chose {one_input} to add. Is that correct?\n 1 for yes,\n 2 for no.\n "))
                        if one_continue == 1:
                            self.e_list.append(one_input)
                            print(f"{user_input} added to list")
                        else:
                            print("Retype your input")
                            continue

                    # Remove
                    elif user_input == 2:
                        if len(self.e_list) == 0:
                            print("List is empty. Action invalid")
                            continue

                        print(f"") # fix this
                        print("Which item would you like to delete? ")

                        two_input:str = int(input("Enter your choice here: ")) # fix this
                        two_continue: int = int(input(f"You chose {}. Is that correct?\n 1 for yes,\n 2 for no.\n: ")) # fix this

                        if two_continue == 1:
                            self.e_list.remove(two_input) # fix this
                            print(f"Successfully removed {two_input} from list")
                        else:
                            print("Retype your input")
                            continue
                    
                    #Delete
                    elif user_input == 3:
                        print("Your list: \n")
                        print(f" {item}," for item in self.e_list)
                        print("Would you like to delete the contents of the entire list?\n 1 for yes,\n 2 for no.\n")
                        three_input: int = int(input("Enter your choice here: "))
                        if three_input == 1:
                            self.e_list.clear()
                        elif three_input == 2:

                        else:
                            print("Retype your input")



            # No           
            elif user_check == 2:
                print("You've chosen to keep your items intact")
                print("Moving on..")
                break
            
            # Invalid input
            else:
                print("Invalid input. Try again")
                continue
            
        return self.e_list
    
    def e_roulette(self, e_list:list[str])-> str:

        """
        Takes a list containing strings and returns a random string from that list
        """

        
        return self.e_focus

    

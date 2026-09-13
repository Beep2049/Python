import pywhatkit
import time


class MassText():

    def __init__(self) -> None:
        self.phone_numbers: list[str] = []
        self.results: dict[str, int] = {'Success': 0, 'Failure' : 0}
        self.text_message: str = ''

    def get_phone_numbers(self) -> list[str]:

        """
            function that takes user input in the form of a string
            if conditions are met, the string is validated as a phone number and
            is added to the list. Returns a list of 'phone number' 
        """
        
        # Conditions checking to see if number is valid
        print("Welcome to the Mass Text Script\n")
        while True:

            rec_num: str = input("Enter the number you want to text (include the country code: ) \n").strip()
            cleaned_num: str = rec_num.replace(" ","").replace("-","").replace("(", "").replace(")","")

            # Too Short
            if len(cleaned_num) < 4:
                print("Phone number is too short, try again.\n")
                continue

            # Too Long
            if len(cleaned_num) > 15:
                print("Phone number is too long, try again.\n")
                continue

            # Is not a string of numbers
            if(cleaned_num).isdigit() != True:
                print("Invalid phone number, try again.\n")
                continue

            else:
                self.phone_numbers.append(cleaned_num)

            print(f"Current list of phone_numbers: {self.phone_numbers}\n")

        # Condition to check if user wants to add more phone_numbers
            add_rec_num: str = input("Would you like to add more phone_numbers? (Type yes or no): \n").strip().lower()
            if add_rec_num == "no":
                break

        print(f"Final list of phone_numbers: {self.phone_numbers}\n")
        return self.phone_numbers
    
    def create_message(self) -> str:

        """
            function that takes in input and returns a message string
        """
        
        while True:
            self.text_message = input("Type your message here: \n")

            print(f"Your current message: {self.text_message}") 

            text_check: str = input("Is this what you want to send?: \n").strip().lower()

            if text_check == "yes":
                print(f"Message to be ready to be sent: {self.text_message}\n")
                break
            else:
                print("Follow the instructions to retype your message. \n")
                continue
            
        return self.text_message

    def send_message(self)-> None:

        """
            function loops over the list in order to send the 
            message to the recipient/phone number
        """

        for i, number in enumerate(self.phone_numbers, start=1):
            # Conditions to be met to send message

            # List cannot be empty
            if len(self.phone_numbers) == 0:
                print("Phone Number list empty. Closing script")
                return

            # Text Message must be set
            if self.text_message.strip == ():
                print("Set Message is empty. Closing script")
                return  

            # If both are true
            print(f"Sending Text Message {i}/{len(self.phone_numbers)}\n")
            try:

                pywhatkit.sendwhatmsg_instantly(
                    phone_no=number,
                    message=self.text_message,
                    wait_time=15,
                    close_time=5
                )

            # If success
                print(f"Message sent to {number} \n")
                self.results['Success'] += 1

            # Pause between text message
                if i < len(self.phone_numbers):
                    print("Waiting 30 seconds before attempting the next text message\n")
                    time.sleep(30)

            # If failure    
            except Exception as error:
                print(f"Failed to send to {number}: {error} \n")
                self.results['Failure'] += 1
            
            # Pause between text message
            if i < len(self.phone_numbers):
                    print("Waiting 30 seconds before attempting the next text message\n")
                    time.sleep(30)

        
        print("Results: \n")
        print(f"Successful Texts sent: {self.results['Success']} / {len(self.phone_numbers)} \n")
        print(f"Failed Texts : {self.results['Failure']} / {len(self.phone_numbers)} \n")



if __name__ == "__main__":
    text_bot= MassText()
    text_bot.get_phone_numbers()
    text_bot.create_message()
    text_bot.send_message()

        






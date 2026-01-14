def menu(): # defining the menu function
   menu = {
      # Drinks - 2 AED
      1: ("Water", 2), 2: ("Iced Tea", 2), 3: ("Iced Coffee", 2), 4: ("Chocolate Milk", 2), 5: ("Strawberry Milk", 2), 6: ("Lemonade", 2),
      
      # Chips - 4 AED
      11: ("Lays", 4), 12: ("Cheetos", 4), 13: ("Doritos", 4), 14: ("Chips Oman", 4), 15: ("Sunbites", 4), 16: ("Takis", 4), 
      
      # Chocolates - 2 AED
      21: ("Snickers", 2), 22: ("KitKat", 2), 23: ("Bounty", 2), 24: ("Mars", 2), 25: ("Cadbury", 2), 26: ("Kinder Joy", 2),
      
      # Soft Drinks - 3 AED
      31: ("Pepsi", 3), 32: ("Coca-Cola", 3), 33: ("Mtn Dew", 3), 34: ("Sprite", 3), 35: ("7-up", 3), 36: ("Fanta", 3),
      
      # Fruit Juices - 2.50 AED
      41: ("Apple Juice", 2.50), 42: ("Orange Juice", 2.50), 43: ("Mango Juice", 2.50), 44: ("Pineapple Juice", 2.50), 45: ("Mixed Berry Juice", 2.50), 46: ("Mixed Fruit Juice", 2.50),
      
      # Candy - 2 AED
      51: ("M&Ms", 2), 52: ("Skittles", 2), 53: ("Smarties", 2), 54: ("Peppermint Gum", 2), 55: ("Spearmint Gum", 2), 56: ("Bubblegum", 2), 57: ("Lollipop", 2)
   }
   
   print("Vending Machine") # this block prints the greeting text to the user.
   print("") # these help with the formatting of the UI by spacing out certain text blocks, making the console look less cluttered. you'll see these a lot throughout the code.
   print("Menu:")
   print("")
   
   print ("Drinks - 2 AED")
   for code in range(1, 7): # calls to display the range of drinks on the menu.
      print(f"{code} - {menu[code][0]}")
      
   print("")

   print ("Chips - 4 AED")
   for code in range(11, 17): # calls to display the range of chips on the menu.
      print(f"{code} - {menu[code][0]}")
   
   print("")
      
   print ("Chocolates - 2 AED")
   for code in range(21, 27): # calls to display the range of chocolates on the menu.
      print(f"{code} - {menu[code][0]}")
      
   print("")
   
   print ("Soft Drinks - 3 AED")
   for code in range(31, 37): # calls to display the range of soft drinks on the menu.
      print(f"{code} - {menu[code][0]}")
      
   print("")
      
   print ("Fruit Juice - 2.50 AED")
   for code in range(41, 47): # calls to display the range of fruit juices on the menu.
      print(f"{code} - {menu[code][0]}")
      
   print("")
      
   print ("Candy - 2 AED")
   for code in range(51, 58): # calls to display the range of candies on the menu.
      print(f"{code} - {menu[code][0]}")
   
   print ("")
   
def userinputmoney(): # this function handles the user's input of money.
 while True: # begin loop
  money = (input("Insert Money: ")) # asks the user for the amount of money they wish to insert into the machine.
  try: # try and except block to check the validity of the user's input and store it if it is valid. 
     float(money)
     return money # end loop
  except ValueError: # prompts the user to enter a valid integer or float value to the machine if they didn't do so.
     print("Please enter a valid *number* amount for the transaction.")

def userinputchoice(): # this function handles the user's input of choice.
 while True: 
     choice = (input("Enter your order (Enter a number code from the menu): "))
     if choice.isdigit(): # checks if the user entered a valid number.
         return choice
     else:
         print ("Please enter a valid *number* code from the menu.")
         
def vendingmachine(money, choice): # defining the main vending machine function.
    menu = {
      # Drinks - 2 AED
      1: ("Water"), 2: ("Iced Tea"), 3: ("Iced Coffee"), 4: ("Chocolate Milk"), 5: ("Strawberry Milk"), 6: ("Lemonade"),
      
      # Chips - 4 AED
      11: ("Lays"), 12: ("Cheetos"), 13: ("Doritos"), 14: ("Chips Oman"), 15: ("Sunbites"), 16: ("Takis"), 
      
      # Chocolates - 2 AED
      21: ("Snickers"), 22: ("KitKat"), 23: ("Bounty"), 24: ("Mars"), 25: ("Cadbury"), 26: ("Kinder Joy"),
      
      # Soft Drinks - 3 AED
      31: ("Pepsi"), 32: ("Coca-Cola"), 33: ("Mtn Dew"), 34: ("Sprite"), 35: ("7-up"), 36: ("Fanta"),
      
      # Fruit Juice - 2.50 AED
      41: ("Apple Juice"), 42: ("Orange Juice"), 43: ("Mango Juice"), 44: ("Pineapple Juice"), 45: ("Mixed Berry Juice"), 46: ("Mixed Fruit Juice"),
      
      # Candy - 2 AED
      51: ("M&Ms"), 52: ("Skittles"), 53: ("Smarties"), 54: ("Peppermint Gum"), 55: ("Spearmint Gum"), 56: ("Bubblegum"), 57: ("Lollipop")
   }
    
    two_aed = {1, 2, 3, 4, 5, 6, 21, 22, 23, 24, 25, 26, 51, 52, 53, 54, 55, 56, 57} # classifying all vending machine items under their respective price.
    twofifty_aed = {41, 42, 43, 44, 45, 46}
    three_aed = {31, 32, 33, 34, 35, 36}
    four_aed = {11, 12, 13, 14, 15, 16}
    
    choice = int(choice) # converts the needed values into the necessary type for the code to work right.
    money = float(money)
    
    if choice in menu: # checks if the user's choice is in the menu.
       print(f"You have selected {menu.get(choice)}.") # prints the name of their selected item.
       print("")
       if choice in two_aed: # considers the price of the menu item and processes it with the user's money balance.
          if money >= 2.0:
             print(f"*Dispensing {menu.get(choice)}*") # if the transaction is successful, the user gets their item and their change.
             print(f"Your change is: {money - 2} AED")
             print(f"Enjoy your {menu.get(choice)}!")
          else:
             print(f"TRANSACTION CANCELLED: Insufficient Balance. (Need {2 - money} AED)") # tells the user if they don't have enough money. and how much they are lacking if so.
       elif choice in twofifty_aed:
          if money >= 2.50:
             print(f"*Dispensing {menu.get(choice)}*")
             print(f"Your change is: {money - 2.50} AED")
             print(f"Enjoy your {menu.get(choice)}!")
          else:
             print(f"TRANSACTION CANCELLED: Insufficient Balance. (Need {2.50 - money} AED)")
       elif choice in three_aed:
          if money >= 3.0:
             print(f"*Dispensing {menu.get(choice)}*")
             print(f"Your change is: {money - 3} AED")
             print(f"Enjoy your {menu.get(choice)}!")
          else:
             print(f"TRANSACTION CANCELLED: Insufficient Balance. (Need {3 - money} AED)")
       elif choice in four_aed:
          if money >= 4.0:
             print(f"*Dispensing {menu.get(choice)}*")
             print(f"Your change is: {money - 4} AED")
             print(f"Enjoy your {menu.get(choice)}!")
          else:
             print(f"TRANSACTION CANCELLED: Insufficient Balance. (Need {4 - money} AED)")
    else:
       print("ERROR: Please enter a valid option from the menu.") # prints when the user inputs a number that isn't part of the menu dictionary.
     
menu() # calls to display the vending machine menu.
while True: # begin program loop.
 vendingmachine(userinputmoney(), userinputchoice()) # the main vending machine function requires the arguments given from the two functions that handle money and user choice, which are the ones prompted to the user.
 print("")
 userinput = input("Would you like to order again? y/n: ").lower() # after executing the main functions, this prompts the user if they would like to use the machine again.
 if userinput == "y": # works with both upper and lowercase inputs of 'y'. 
    continue # restarts the loop.
 else:
    print("Thank you for visiting!") # goodbye message.
    break # terminates the loop and closes the machine. 
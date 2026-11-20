c = True
"""this is the main file that runs the program and allows the user to choose what they want to do.
it also creates the inventory file, the basket file, and the transactions file if they don't exist and adds the items to the inventory file if they don't exist
"""
from pathlib import Path
item_list = ["Frozen Ham \n50 \n0", "Frozen Chicken \n50 \n0","Canned Yams \n5 \n0",
              "Canned Corn \n5 \n0", "Canned Green beans \n5 \n0", "Canned Carrots \n5 \n0", 
              "Canned Peas \n5 \n0", "Canned Fruit \n5 \n0", "Canned Pumpkin \n5 \n0", "Canned Milk \n5 \n0",
              "Instant Mashed Potatoes \n8 \n0", "Potatoes \n5 \n0", "Sugar \n15 \n0", "Flour \n10 \n0", 
              "Cranberry Sauce \n5 \n0", "Pie Crust \n8 \n0", "Pie Filling \n5 \n0", "Stuffing Mix \n10 \n0",
              "Gravy Mix \n1 \n0", "Bread mix \n5 \n0", "Cookie Mix \n5 \n0", 
              "Cake Mix and Icing \n5 \n0", "Cooking Oil \n8 \n0", "Mac n Cheese \n2 \n0", "Canned Meats \n10 \n0", "Peanut Butter \n8 \n0",
              "Boxed Meal Kits \n5 \n0", "Canned Soup \n5 \n0", "Quick Meals \n1 \n0"]

txt_folder = Path("txt")
txt_folder.mkdir(parents=True, exist_ok=True)

txt_inventory_path = txt_folder/'inventory.txt'
open(txt_inventory_path, 'a').close()

with open(txt_inventory_path, "r") as f:
    clean_lines = [line.strip() for line in f.read().splitlines()]

existing_inventory = "\n".join(clean_lines)


with open(txt_inventory_path, "a") as write_inventory:
    for item in item_list:
        lines = item.splitlines()
        
        item_that_is_on = f"{lines[0].strip()}\n{lines[1].strip()}"
        
        if item_that_is_on not in existing_inventory:
            write_inventory.write(f"{item.strip()}\n")
            existing_inventory += f"\n{item.strip()}"




     
basket = txt_folder/'basket.txt'
open(basket, 'a').close()

transactions = txt_folder/'transactions.txt'
open(transactions, 'a').close()

while c==True:
    

    

    print ('enter "view" to see current inventory')
    print ('enter "search" to search for an item in the inventory')
    print ('enter "basket" to add/buy/see items in your basket')
    print ('enter "add to inventory" or "add" to add items or quantity of items to the inventory')
    print ('enter "end" to end the program')

    user_input = input().lower()

    if user_input == 'basket':
      print('')
      from basket import *

    elif user_input == 'search':
      print('')
      from search import *

    elif user_input == 'view':
      print('')
      from viewpy import *


    elif user_input == 'end':
            c = False

    
    elif user_input == 'add to inventory' or 'add':
      print("would you like to add an item to the inventory or add to the quantity of an item")
      print('type "item" to add an item and type "quantity" to add an items quantity')


      hi = input().lower()

      if hi == "item":


         
         print("what item would you like to add to the inventory")
         print("Enter item name, cost, and stock separated by commas (e.g., Quick Meals, 1, 0): ")

         item_item_add = input().lower()
         parts = [part.strip() for part in item_item_add.split(",")]
         formatted_item = "\n".join(parts)

         with open(txt_inventory_path, "a+") as inventory_item:
            
            inventory_item.write (f"\n{formatted_item}")
            
          

          
      elif hi == "quantity":

         
         print("what item would you like to add quantity to")


         item_qty_name = input().strip().lower()

         print("how many of that item would you like to add")

         item_qty = int(input())

         with open(txt_inventory_path, "r") as file:
               lines = file.readlines()
               
               lin = [line.strip().lower() for line in lines]

               imen = lin[0::3]
               cmen = lin[1::3]
               smen = lin[2::3]
               found = False
               for idx, item in enumerate(imen):
                
                if item_qty_name in item:
        
                 current_smen = int(smen[idx])
                 updated_smen = current_smen + item_qty

        
                 smen_line_index = (idx * 3) + 2
                 lines[smen_line_index] = f"{updated_smen}\n"
                 found = True

                 print(f"Updated {lines[idx * 3].strip()} stock from {current_smen} to {updated_smen}.")
                 

                if found:
                 with open(txt_inventory_path, "w") as file:
                  file.writelines(lines)
                else:
                  print(f"'{item_qty_name}' was not found. Items in imen: {imen}")
               




          
       


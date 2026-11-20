t = True  
""""this is the search file it lets you search for an item in the inventory and if we have it in stock it will let you know the price of the item and if you want to add it to your basket or exit the search file. if we don't have it in stock it will let you know and ask if you want to see what items we have in stock"""
from pathlib import Path
txtFolder_path = Path('txt')
txtfile_path = txtFolder_path/'inventory.txt'  
while t==True:

    print('enter the name of the item you want to see in the inventory')
    item_name = input().lower

    b = False
    with open(txtfile_path, 'r') as inventory:
      lin = inventory.read().splitlines()

      items = lin[0::3]
      costs = lin[1::3]
      stock = lin[2::3]

    # Loop through the 3 lists at the same time
      for item, cost, qty in zip(items, costs, stock):
       cleaned_item = item.strip()
    
     # Note: Using item_name.lower() instead of item_name()
       if cleaned_item.lower() == item_name():
        b = True
        if int(qty) >0:
            print(f"We have {cleaned_item} worth {cost}$ ({qty} in stock).")
        
        if int(qty) <= 0:
            print(f"Sorry, {cleaned_item} is currently out of stock.")
            break

        print("Enter 'basket' or 'add' to add, or enter 'exit' to exit:")
        input_basket_or_exit = input().lower()
        
        if input_basket_or_exit in ['basket', 'add']:
            with open('txt/basket.txt', 'a') as basket:
                basket.write(f"{cleaned_item}\n{cost}$\n")
            print(f"{cleaned_item} has been added to your basket.")
            
        elif input_basket_or_exit == 'exit':
            t = False
        
        break  # Stop searching once the item is found

    # Runs if the loop finishes and the item was never found
    if not b:
     print(f"We don't have {item_name}. Do you want to check what items we have in stock? (yes/no)")
     input_check = input().lower()
     if input_check == 'yes':
           from viewpy import *
     elif input_check == 'no':
            t = False  # Ends your outer while loop
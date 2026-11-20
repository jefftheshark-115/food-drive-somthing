t = True 
"""this is the file that allows the user to search for and input items into their basket. 
it also allows the user to see what they have in their basket and the total cost of the items in their basket
it will also udate the transactions file with the items in the basket and the total cost of the items in the basket when the user exits the program"""
from collections import Counter
from pathlib import Path
from datetime import datetime
txtFolder_path = Path('txt')
txtiventory_path = txtFolder_path/'inventory.txt'
txtfile_path = txtFolder_path/'basket.txt' 
while t==True:
    print('type "see basket" to see what you have in your basket')
    print('type "add item" to add an item to your basket')
    print('type "tab" to see the top 5 and bottom 5 amounts of items in your basket')
    print('type "remove items" or "remove" to remove all items from your basket')
    print('type "exit" to go back to the main menu')
    before_if_else_input = input().lower()

    if before_if_else_input == 'see basket':


        with open(txtfile_path, 'r') as basket:
            lines = basket.read().splitlines()
                    
            items = lines[0::2]  # Get every first line starting from the second line (index 0)

            item_counts = Counter(items)

            item_costs = lines[1::2]  # Get every second line starting from the first line (index 1)

            duplicates_distribution_items = {item: count for item, count in item_counts.items() if count > 0}
            duplicates_distribution_costs = {item: cost for item, cost in zip(items, item_costs) if item in duplicates_distribution_items}
            duplicates_distribution_combined = {item: {'count': duplicates_distribution_items[item], 'cost': duplicates_distribution_costs[item]} for item in duplicates_distribution_items} # combines the two dictionaries into one dictionary with the item name as the key and a dictionary with the count and cost as the value

            print(duplicates_distribution_combined)#tells you what items you have and the amount and cost of each item in your basket

            total_cost = 0
            with open(txtfile_path, 'r') as basket:
                for line_num, line in enumerate(basket, start=1):
                    if line_num % 2 == 0:
                        numbers_lines = line.strip()
                        total_cost += float(numbers_lines)
                        
            print(f"Total Cost: {total_cost}$")
            print("do you want to buy these items? (yes/no)")
            buy_input = input().lower()
            if buy_input == 'yes':
                with open('txt/transactions.txt', 'a') as transactions:
                    with open(txtfile_path, 'r') as basket:
                                    lines = basket.read().splitlines()
                    
                                    items = lines[0::2] 

                                    item_counts = Counter(items)

                                    item_costs = lines[1::2] 

                                    duplicates_distribution_items = {item: count for item, count in item_counts.items() if count > 0}
                                    duplicates_distribution_costs = {item: cost for item, cost in zip(items, item_costs) if item in duplicates_distribution_items}
                                    duplicates_distribution_combined = {item: {'count': duplicates_distribution_items[item], 'cost': duplicates_distribution_costs[item]} for item in duplicates_distribution_items}

                    transactions.write(f"Items Purchased: {duplicates_distribution_combined}\n")
                            
                           
                    transactions.write(f"Total Cost: {total_cost}$\n")
                    transactions.write(f"Date: {datetime.now().strftime('%Y-%m-%d %I:%M %p')}\n")
                print("thank you for your purchase!")
                t = False
                break
            elif buy_input == 'no':
                print("do you want to continue shopping? (yes/no)")
                continue_shopping_input = input().lower()
                if continue_shopping_input == 'no':
                    t = False
                    break
                elif continue_shopping_input == 'yes':
                    continue

    elif before_if_else_input == 'remove items' or before_if_else_input == 'remove item' or before_if_else_input == 'remove':
            with open(txtfile_path, 'w') as basket:
                basket.write('')
            




    elif before_if_else_input == 'add item':
       print("\nadd items to your basket by entering the name of the item you want to add if we don't have it in stock we will let you know")
       item_name = input('enter item name:').strip().lower()

       item_found = False
       current_stock_item = ""
       current_stock_cost = ""

       is_item_line = True

       with open(txtiventory_path, 'r') as inventory:
         lin = [line.strip() for line in inventory.read().splitlines() if line.strip()]

         items = lin[0::3]
         costs = lin[1::3]
         items_that_inventory_has = lin[2::3]
       

         for i, (current_stock_item, current_stock_cost, stock_qty) in enumerate(zip(items, costs, items_that_inventory_has)):
           if item_name == current_stock_item.lower():
            available_stock = int(stock_qty)
            matched_index = i

            if available_stock > 0:
              print(f"{current_stock_item} is in stock ({available_stock} available) for {current_stock_cost} $.")
              item_found = True
            else:
              print(f"Sorry, {current_stock_item} is out of stock.")
            break
            

         if item_found == True:
             
             print("do you want to add it? (yes/no)")
             add_item_input = input().strip().lower()
             if add_item_input == 'yes':
                 print("how many would you like to add? (enter a number)")
                 quantity = int(input().strip())

                 if quantity <= available_stock:

                    with open(txtfile_path, 'a') as basket:
                       for _ in range(quantity):
                             basket.write(f"{current_stock_item}\n{current_stock_cost}\n")
                    new_stock = available_stock - quantity
                    lin[(matched_index * 3) + 2] = str(new_stock)
                    with open(txtiventory_path, 'w') as inventory:
                        for line in lin:
                         inventory.write(f"{line}\n")



                    print("do you want to add another item to your basket? (yes/no)")
                    if_add_another_item = input().strip().lower()
                    if if_add_another_item == 'no':
                      continue 
                    elif if_add_another_item == 'yes':
                      continue


                       
                 else:
                     print(f"we only have {available_stock} {current_stock_item}")
                     print("do you want to see the items and stock we have? (yes/no)")
                     stock_items_we_have = input().strip().lower()
                     if stock_items_we_have == 'yes':
                        try:
                         from viewpy import *
                        except ImportError:
                            print("Could not load viewpy library.")
                            break
                 
                     elif stock_items_we_have == 'no':
                        print("do you want to continue shopping? (yes/no)")

                        else_continue_shoping_stock = input().strip().lower()

                        if else_continue_shoping_stock == 'no':
                         t = False
                         break
                        elif else_continue_shoping_stock == 'yes':
                              continue
                    
                     else:  
                         print("not a valid input, do you want to continue shopping? (yes/no)")
                         not_valid_input = input().strip().lower()
                         if not_valid_input == 'no':
                               t = False
                               break
                         elif not_valid_input == 'yes':
                               continue


             elif add_item_input == 'no':
                 print("do you want to continue shopping? (yes/no)")
                 if_continue_shopping = input().strip().lower()
                 if if_continue_shopping == 'no':
                      t = False
                      break
                 elif if_continue_shopping == 'yes':
                      continue
                 
         else:
              
              print("do you want to see the items and stock we have? (yes/no)")
              something = input().strip().lower()
              if something == 'yes':
                 try:
                    from viewpy import *
                 except ImportError:
                    print("Could not load viewpy library.")
                    break
                 
              elif something == 'no':
                    print("do you want to continue shopping? (yes/no)")

                    else_continue_shoping = input().strip().lower()

                    if else_continue_shoping == 'no':
                      t = False
                      break
                    elif else_continue_shoping == 'yes':
                      continue
                    
              else:  
                    print("not a valid input, do you want to continue shopping? (yes/no)")
                    not_valid = input().strip().lower()
                    if not_valid == 'no':
                      t = False
                      break
                    elif not_valid == 'yes':
                      continue


    elif before_if_else_input == 'tab':
        with open(txtfile_path, 'r') as basket:
            lines = basket.read().splitlines()
                    
            items = lines[0::2]  # Get every first line starting from the second line (index 0)

            item_counts = Counter(items)

            item_costs = lines[1::2]  # Get every second line starting from the first line (index 1)

            duplicates_distribution_items = {item: count for item, count in item_counts.items() if count > 0}
            duplicates_distribution_costs = {item: cost for item, cost in zip(items, item_costs) if item in duplicates_distribution_items}
            duplicates_distribution_combined = {item: {'count': duplicates_distribution_items[item], 'cost': duplicates_distribution_costs[item]} for item in duplicates_distribution_items} # combines the two dictionaries into one dictionary with the item name as the key and a dictionary with the count and cost as the value

            sorted_items = sorted(duplicates_distribution_combined.items(), key=lambda x: x[1]['count'], reverse=True)
            
            top_5_items = sorted_items[:5]
            bottom_5_items = sorted_items[-5:]

            print("Top 5 Items:")
            for item, data in top_5_items:
                print(f"{item}: Count: {data['count']}, Cost: {data['cost']}$")

            print("\nBottom 5 Items:")
            for item, data in bottom_5_items:
                print(f"{item}: Count: {data['count']}, Cost: {data['cost']}$")
    elif before_if_else_input == 'exit':
        t = False
        print("")
        break
    

       

     

                         
                 
          
          


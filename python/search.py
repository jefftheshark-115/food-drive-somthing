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
     
        for line_num, item in enumerate(inventory, start=1):
          
          

          if line_num % 2 != 0:#cheacks the odd lines in the inventory file which are the item names
             cleaned_item = item.strip()
             if cleaned_item.lower() == item_name():#cheacks if the item name entered by the user is in the inventory file and lowers the case of both the item name and the input to make it case insensitive
                 
                 point = str(inventory.readline()).strip()

                 print(f"we have {cleaned_item} worth {point}")

                 b = True

                 print ("enter basket to add, enter exit to exit")

                 input_basket_or_exit = input().lower()

                 if input_basket_or_exit == 'basket' or input_basket_or_exit == 'add': #cheacks if the user wants to add the item to their basket
                     
                     with open('txt/basket.txt', 'a') as basket:
                         
                         basket.write(f"{cleaned_item}\n{point}\n")

                     print(f"{cleaned_item} has been added to your basket")


                 elif input_basket_or_exit == 'exit': #brecks the loop if the user wants to exit
                        t = False
                        break
                
        else:# executes if the for loop completes without finding the item in the inventory
              if b == False:# cheacks if the item was not found in the inventory
                 print(f"do you want to cheack what items we have in stock? as we don't have {item_name} in stock")
                 input_check = input().lower()
                 if input_check == 'yes':
                   from viewpy import *
                   
                 elif input_check == 'no':
                   break
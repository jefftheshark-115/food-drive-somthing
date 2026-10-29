t = True  
from pathlib import Path
txtFolder_path = Path('txt')
txtfile_path = txtFolder_path/'inventory.txt'  
while t==True:

    print('enter the name of the item you want to see in the inventory')
    item_name = input()

    b = False
    with open(txtfile_path, 'r') as inventory:
     
        for line_num, item in enumerate(inventory, start=1):
          
          cleaned_item = item.strip()

          if line_num % 2 == 0:#cheacks the even lines in the inventory file which are the item names
             
             if cleaned_item.lower() == item_name.lower():#cheacks if the item name entered by the user is in the inventory file and lowers the case of both the item name and the input to make it case insensitive
                 
                 point = str(inventory.readline()).strip()

                 print(f"we have {cleaned_item} worth {point}")

                 b = True

                 print ("enter basket to add, enter exit to exit")

                 if input().lower() == 'basket' or input().lower() == 'add': #cheacks if the user wants to add the item to their basket
                     
                     with open('txt/basket.txt', 'a') as basket:
                         
                         basket.write(f"{cleaned_item}\n{point}\n")

                     print(f"{cleaned_item} has been added to your basket")


                 elif input().lower() == 'exit': #brecks the loop if the user wants to exit
                        t = False
                        break
                
        else:# executes if the for loop completes without finding the item in the inventory
              if b == False:# cheacks if the item was not found in the inventory
                 print(f"do you want to cheack what items we have in stock? as we don't have {item_name} in stock")
                 if input().lower() == 'yes':
                   from viewpy import *
                   
                 elif input().lower() == 'no':
                   break
                   break
t = True  
from pathlib import Path
txtFolder_path = Path('txt')
txtiventory_path = txtFolder_path/'inventory.txt'
txtfile_path = txtFolder_path/'basket.txt'  
while t==True:

    print("add items to your basket by entering the name of the item you want to add if we don't have it in stock we will let you know")
    item_name = input()

    with open(txtiventory_path, 'r') as inventory, open(txtfile_path, 'r') as basket:

        cost = str(basket.readline()).strip()

        for line_num, item in enumerate(inventory, start=1):
          
          if line_num % 2 == 0:
             if item_name.lower() == item.strip().lower():
                 
                 print(f"{item_name} is already in your basket do you want to add another")

                 if input() == 'yes':
                     
                     print("how many would you like to add?")

                     quantity = int(input())

                     for _ in range(quantity):
                         
                         with open('txt/basket.txt', 'a') as basket:
                             
                             basket.write(f"{item_name}\n{cost}\n")

                     print(f"{quantity} {item_name}(s) have been added to your basket")

                 elif input() == 'no':
                     
                     print("do you want to add another item to your basket?")

                     if input() == 'yes':
                         
                         break
                     
                     if input() == 'no':
                         
                         t = False

                         break
             else:
                 
                 print(f"{item_name} is not in the inventory.")
                 print("do you want to cheack what items we have in stock?")
                 if input() == 'yes':
                     from viewpy import *
                     break
                     
                 elif input() == 'no':
                     break

                         
                 
          
          


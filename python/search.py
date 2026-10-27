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
          if line_num % 2 == 0:
             if cleaned_item == item_name:
                 point = str(inventory.readline()).strip()

                 print(f"we have {cleaned_item} worth {point}")

                 b = True
                 print ("enter basket to add, enter exit to exit")
                 if input() == 'basket':
                     with open('txt/basket.txt', 'a') as basket:
                         basket.write(f"{cleaned_item}\n{point}\n")
                     print(f"{cleaned_item} has been added to your basket")
                     t = False
                 if input() == 'exit':
                     break
                
    if not b:
         print(f"{item_name} is not in the inventory.")
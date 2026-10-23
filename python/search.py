t = True  
from pathlib import Path
txtFolder_path = Path('txt')
txtfile_path = txtFolder_path/'inventory.txt'  
while t==True:

    print('enter the name of the item you want to see in the inventory')
    item_name = input()

    b = False
    with open(txtfile_path, 'r') as inventory:
     
     for item in inventory:
            cleaned_item = item.strip()

            if item_name.lower() == cleaned_item.lower():
                
                print(f"we have {cleaned_item}")
                b=True
                t = False
                break
                
    if not b:
         print(f"{item_name} is not in the inventory.")
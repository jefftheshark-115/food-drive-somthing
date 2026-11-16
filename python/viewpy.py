"""this is a file that lets you view the items in the inventory and their prices and if you want to add them to your basket or exit the view file
"""
from pathlib import Path
txtFolder_path = Path('txt')
txtfile_path = txtFolder_path/'inventory.txt'  


with open(txtfile_path, 'r+') as inventory:
    for line_num, item in enumerate(inventory, start=1):
               if line_num % 2 != 0:
                 print(item.strip())
inventory.close()
from pathlib import Path
txtFolder_path = Path('txt')
txtfile_path = txtFolder_path/'inventory.txt'  


with open(txtfile_path, 'r+') as inventory:
    for line_num, item in enumerate(inventory, start=1):
               if line_num % 2 == 0:
                 print(item.strip())
inventory.close()
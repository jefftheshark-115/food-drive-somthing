from pathlib import Path
txtFolder_path = Path('txt')
txtfile_path = txtFolder_path/'inventory.txt'  


with open(txtfile_path, 'r+') as inventory:
    for item in inventory:
        print(item.strip())
inventory.close()
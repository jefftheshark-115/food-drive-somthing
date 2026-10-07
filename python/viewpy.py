from pathlib import Path
txtFolder_path = Path('txt')
txtfile_path = txtFolder_path/'inventory.txt'  


with open(txtfile_path, 'r+') as invtory:
    for item in invtory:
        print(item.strip())
invtory.close()
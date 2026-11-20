"""this is a file that lets you view the items in the inventory and their prices and if you want to add them to your basket or exit the view file
"""
from pathlib import Path
txtFolder_path = Path('txt')
txtfile_path = txtFolder_path/'inventory.txt'  



with open(txtfile_path, 'r') as inventory:
        lin = [line.strip() for line in inventory.read().splitlines() if line.strip()]

        items = lin[0::3]
        costs = lin[1::3]
        stock = lin[2::3]
        for item, qty, cost in zip(items, stock, costs):
         print(f"{item}: {qty} in stock: costing {cost}$")
    

inventory.close()
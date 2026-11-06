c = True
from pathlib import Path
item_list = ["Frozen Ham, \n50", "Frozen Chicken, \n50","Canned Yams, \n5", "Canned Corn, \n5", "Canned Green beans, \n5", "Canned Carrots, \n5", "Canned Peas, \n5", "Canned Fruit, \n5", "Canned Pumpkin, \n5", "Canned Milk, \n5", "Instant Mashed Potatoes, \n8", "Potatoes, \n5", "Sugar, \n15", "Flour, \n10", "Cranberry Sauce, \n5", "Pie Crust, \n8", "Pie Filling, \n5", "Stuffing Mix, \n10", "Gravy Mix, \n1", "Bread mix, \n5", "Cookie Mix, \n5", "Cake Mix and Icing, \n5", "Cooking Oil, \n8", "Mac n Cheese, \n2", "Canned Meats, \n10", "Peanut Butter, \n8", "Boxed Meal Kits, \n5", "Canned Soup, \n5", "Quick Meals, \n1"]
txt_folder = Path("txt")
txt_folder.mkdir(parents=True, exist_ok=True)

txt_inventory_path = txt_folder/'inventory.txt'
open(txt_inventory_path, 'a').close()
write_inventory = open(txt_inventory_path, 'a')



for item in item_list:
    if item not in open(txt_inventory_path).read():
     write_inventory.write(f'{item}\n')
write_inventory.close()
basket = txt_folder/'basket.txt'
open(basket, 'a').close()

transactions = txt_folder/'transactions.txt'
open(transactions, 'a').close()

while c==True:
    

    

    print ('enter view to see current inventory')
    print ('enter search to search for an item in the inventory')
    print ('enter basket to see your basket')

    print ('enter end to exit the program')

    if input() == 'basket':
      from basket import *
    if input() == 'search':
      from search import *
    if input() == 'view':
      from viewpy import *
    if input() == 'end':
        c = False

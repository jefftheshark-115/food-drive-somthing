c = True
while c==True:
    print ('enter view to see current inventory')
    print ('enter search to search for an item in the inventory')
    
    if input() == 'search':
      from search import *
    if input() == 'view':
      from viewpy import *
    if input() == 'end':
        c = False

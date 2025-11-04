ulist = [2, 4, 6, 8, 10, 12, 14, 16]

found = False

searchTerm = int(input('enter a search term: '))


for x in range(len(ulist)):
    
    if (searchTerm == ulist[x]):
        
        found = True
        
    if found:
        
        print('found data item')
    
    else:
        print('data item not found')

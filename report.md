Report technical elements Superpy project

Check inventory for available product and remove from inventory to write to sold/expired list

One of the first big challenges I faced was the checking for availability of a product in the inventory file. Mainly on how to remove the product from the inventory when it was sold. Eventually I solved it by creating a list of all products + info in the inventory file. This way I could use the list.remove() function and write the remaining list back into the inventory file.


Pdf creator

this was my own idea and I did not even know if it was possible. I found some instructions and code snippets online to start and set up the pdf page. Then It turned out that it wrote all that I wanted, but I didn’t create new pages when the first one was full. Online I found that ‘pdf.showPage()’ creates a new page. But the new issue was that this page was created before the text was written down, this took me a long time to figure out. Turned out that is had to use the ‘drawtext()’ function before the showpage() function. In order for the text to be written down…

Double for loop to check for inventory vs preferred stock

Another challenge came with the latest addition to the project, where I wanted to make a tool where the stock levels per product would be evaluated, to see whether enough stock is present. To do this a ‘preferred stock level’ file needs to be present with the products and the preferred amount in stock. 
The challenge was to compare and combine the different product dictionaries, with the current stock from the inventory and the preferred stock from the file. I imaginged a double for loop would be needed to iterate over the two files and find matches. The hardest part was to assign zero actual stock to products that did not match between the lists. This was solved by adding zero actual stock every feature and overwriting the zero if actual stock was present. Eventually the shortest written code was the best solution: 



    merged_dict = []
    for item_pr in preferred_stock_list:
        new_dict = item_pr.copy()
        new_dict.setdefault('amount_current', '0')
        for item_ac in actual_stock:
            if item_pr['product'] == item_ac['product']: 
                new_dict.update({'amount_current': item_ac['amount']})
        merged_dict.append(new_dict)
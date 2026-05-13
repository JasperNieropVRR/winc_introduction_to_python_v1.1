# Imports
from argparse import *
import csv
from datetime import date, timedelta
from datetime import datetime as dt
import uuid
from reportlab.pdfgen import canvas
from reportlab.lib import colors

# Do not change these lines.
__winc_id__ = "a2bc36ea784242e4989deb157d527ba0"
__human_name__ = "superpy"


# Your code below this line.
def main():
    pass

def read_date_from_file():
        fieldlines_date= ('date_string', 'niks')
        with open('superpy/date.csv', 'r+', newline='') as date_csv: 
            date_reader = csv.DictReader(date_csv, fieldnames = fieldlines_date)
            for line in date_reader:
                datum = line
            setted_date = convert_date_str2date(datum['date_string'])
            return setted_date

def write_date_to_file(setted_date):
    fieldlines_date= ('date_string', 'niks')
    with open('superpy/date.csv', 'r+', newline='') as date_csv: 
           date_writer = csv.DictWriter(date_csv, fieldnames = fieldlines_date)
           date_writer.writerow({'date_string': setted_date, 'niks': None})
           
def set_date2(advance_days = 0):
    setted_date = read_date_from_file()       
        
    date_today = date.today()
    setted_date = date_today
    if advance_days > 0:
        new_setted_date = setted_date + timedelta(days = advance_days)
    else:
        new_setted_date = setted_date
    write_date_to_file(new_setted_date)


#convert date to type = date
def convert_date_str2date(date_string):
    date_set = dt.strptime(date_string, "%Y-%m-%d")
    date_set = date_set.date()
    return date_set

    #oud
    # date_list = date_string.split("-")
    # year, month, day = int(date_list[0]), int(date_list[1]), int(date_list[2])
    # date_set = date(year, month, day)
    # return date_set

# # set_date function; sets day of today, or defined date in yyyy-mm-dd format from string
# def set_date(date_string = None):
#     if date_string == None:
#        date_set = date.today()
#        return date_set
#     else:
#         convert_date_str2date(date_string)

# advance date based on number of days from today or from a defined date string (yyyy-mm-dd)
# def advance_date(advance_days :int, date_string = None):
#     start_date = set_date2(date_string)
#     date_set = start_date + timedelta(days = advance_days)
#     return date_set


# appends bougth items to inventory.csv and bought.csv
def bought_item(product :str, buy_price :float, expire_date :str, amount = 1):
# check date sturcture
    expire_date = convert_date_str2date(expire_date)
    if expire_date < setted_date: print('You bought an expired product')

# open and read file
    fieldnames_bought = ['buy_id', 'product', 'buy_date', 'buy_price', 'expiry_date']
    fieldnames_inventory = ['buy_id','product','expiry_date']
    with open('superpy/bought.csv', 'a', newline='') as bought_csv, open('superpy/inventory.csv', 'a', newline='') as inventory_csv:
        bought_writer = csv.DictWriter(bought_csv, fieldnames=fieldnames_bought)
        inventory_writer = csv.DictWriter(inventory_csv, fieldnames=fieldnames_inventory)
        

# add to inventory and bought files
        for i in range(amount):
            buy_id_i = uuid.uuid4()
            bought_writer.writerow({'buy_id': buy_id_i, 'product': product, 'buy_date': setted_date, 'buy_price': buy_price, 'expiry_date': expire_date})
            inventory_writer.writerow({'buy_id': buy_id_i, 'product': product, 'expiry_date': expire_date})
        return
        
# checks for enough stock, if not raises error, adds sold items to sold.csv and deletes items from inventory, by making a list first en then truncating and rewriting the inventory.csv file
def sold_item(product, selling_price, amount = 1):
    fieldnames_inventory = ['buy_id','product','expiry_date'] 
    fieldnames_sold = ['sold_id','bought_id','product','selling_price','selling_date']         
    with open('superpy/inventory.csv', 'r+', newline='') as inventory_csv, open('superpy/sold.csv', 'a', newline='') as sold_csv:
        sold_writer = csv.DictWriter(sold_csv, fieldnames=fieldnames_sold)
        inventory_reader = csv.DictReader(inventory_csv, fieldnames=fieldnames_inventory)
        inventory_writer = csv.DictWriter(inventory_csv, fieldnames=fieldnames_inventory)
        
        inventory_list = []
        for line in inventory_reader:
            inventory_list.append(line)
        
        products_in_inventory = [item for item in inventory_list if item['product']== product]
        if len(products_in_inventory) < amount:
            raise SystemError('not enough stock')
        for i in range(amount):
            delete_item = products_in_inventory[i]
            inventory_list.remove(delete_item)
            sold_id = uuid.uuid4()
            sold_writer.writerow({'sold_id': sold_id, 'bought_id': delete_item['buy_id'], 'product': delete_item['product'], 'selling_price': selling_price, 'selling_date': setted_date})
        inventory_csv.seek(0)
        inventory_csv.truncate()
        for item in inventory_list:
            inventory_writer.writerow(item)

#check for expired and expiring items, based on the setted_date
def expired_items():
    fieldnames_inventory = ['buy_id','product','expiry_date'] 
    fieldnames_expired = ['bought_id','product','expiry_date']    
    with open('superpy/inventory.csv', 'r+', newline='') as inventory_csv, open('superpy/expired.csv', 'a', newline='') as expired_csv:
        expired_writer = csv.DictWriter(expired_csv, fieldnames=fieldnames_expired)
        inventory_reader = csv.DictReader(inventory_csv, fieldnames=fieldnames_inventory)
        inventory_writer = csv.DictWriter(inventory_csv, fieldnames=fieldnames_inventory)
        

        inventory_list = []
        for line in inventory_reader:
            line['expiry_date'] = convert_date_str2date(line['expiry_date'])
            inventory_list.append(line)
        
        expired_items = [item for item in inventory_list if item['expiry_date'] < setted_date]
        expiring_items = [item for item in inventory_list if item['expiry_date'] == setted_date]
        number_expired_items = len(expired_items)
        number_expiring_items = len(expiring_items)
        if len(expired_items) == 0: print('No expired items!')
        else: print(f"there are {number_expired_items} newly expired items, check the items in expired.csv")
        print(f'Today {number_expiring_items} items are expiring')
        for expired_item in expired_items:
            inventory_list.remove(expired_item)
            expired_writer.writerow({'bought_id': expired_item['buy_id'], 'product': expired_item['product'], 'expiry_date': expired_item['expiry_date']})

        inventory_csv.seek(0)
        inventory_csv.truncate()
        for item in inventory_list:
            inventory_writer.writerow(item)

#creates a list with the type of products in the inventory
def products_inventory():
    fieldnames_inventory = ['buy_id','product','expiry_date'] 
    with open('superpy/inventory.csv', 'r', newline='') as inventory_csv:
        inventory_reader = csv.DictReader(inventory_csv, fieldnames=fieldnames_inventory)
        inventory_list = []
        for line in inventory_reader:
            product = line['product']
            inventory_list.append(product)
        available_products = set(inventory_list)
        print(f'the available products are: {available_products}')


# creates a list of dictionaries with avaiable products and the stock amounts in the inventory
def stock_inventory():
    fieldnames_inventory = ['buy_id','product','expiry_date'] 
    with open('superpy/inventory.csv', 'r', newline='') as inventory_csv:
        inventory_reader = csv.DictReader(inventory_csv, fieldnames=fieldnames_inventory)
        inventory_list = []
        for line in inventory_reader:
            product = line['product']
            inventory_list.append(product)
        available_product = set(inventory_list)
        available_products = list(available_product)
        dict_inventory = []
        for product in available_products:
            count = inventory_list.count(product) 
            aantal_per_product = {'product': product, 'amount': count}
            dict_inventory.append(aantal_per_product)
       
        print(f'The stock is: {dict_inventory}')
        return dict_inventory

# creates a report summary of the sales between 2 dates
def report_sales(firstdate = date.today(), seconddate = date.today()):
    # check dates for validation, correct type and order
    if type(firstdate) == date: None
    else:
        firstdate = convert_date_str2date(firstdate)
        
    if type(seconddate) == date: None
    else:
        seconddate = convert_date_str2date(seconddate)

    # if firstdate > setted_date or seconddate > setted_date:
    #     raise ValueError ('Inputdate is in the future')
    if firstdate > seconddate:
        firstdate, seconddate = seconddate, firstdate
    else: None

    #sold products
    fieldnames_sold = ['sold_id','bought_id','product','selling_price','selling_date']
    fieldnames_bought = ['buy_id', 'product', 'buy_date', 'buy_price', 'expiry_date']
    with open('superpy/sold.csv', 'r', newline='') as sold_csv, open('superpy/bought.csv', 'r', newline='') as bought_csv:
        sold_reader = csv.DictReader(sold_csv, fieldnames=fieldnames_sold)
        bought_reader = csv.DictReader(bought_csv, fieldnames=fieldnames_bought)

        inventory_list = []
        for item in sold_reader:
            item['selling_date']= convert_date_str2date(item['selling_date'])
            inventory_list.append(item)

        sold_items = [item for item in inventory_list if item['selling_date'] >= firstdate and item['selling_date'] <= seconddate]
        amount_items_sold = len(sold_items)
        print(f'between {firstdate} and {seconddate} you sold {amount_items_sold} items')
        revenue, expenses = 0, 0
        for item in sold_items:
            price = float(item['selling_price'])
            revenue += price
        print(f'the revenue was: {revenue}euro')

        bought_list = []
        for item in bought_reader:
            item['buy_date'] = convert_date_str2date(item['buy_date'])
            bought_list.append(item)

        bought_items = [item for item in bought_list if item['buy_date'] >= firstdate and item['buy_date'] <= seconddate]
        for item in bought_items:
            price = float(item['buy_price'])
            expenses += price
        profit = revenue - expenses

        if profit > 0:
            print(f'your profit is {profit}euro!')
        elif profit == 0:
            print(f'you did not make any profit, nor loss')
        else: print(f'you made a loss of {profit}euro :(')

# creates a pdf report of a month of choice including all sold and bought items and the sales summary
def create_monthly_report(month :int, year = 2026):
    day = int(1)
    firstdate = date(year, month, day)
    if month+1 > 12: 
        month = 1
        year += 1
        seconddate = date(year, month, day)
    else: seconddate = date(year, month+1, day)
    

    # create list of sold items
    fieldnames_sold = ['sold_id','bought_id','product','selling_price','selling_date']
    fieldnames_bought = ['buy_id', 'product', 'buy_date', 'buy_price', 'expiry_date']
    with open('superpy/sold.csv', 'r', newline='') as sold_csv, open('superpy/bought.csv', 'r', newline='') as bought_csv:
        sold_reader = csv.DictReader(sold_csv, fieldnames=fieldnames_sold)
        bought_reader = csv.DictReader(bought_csv, fieldnames=fieldnames_bought)

        inventory_list = []
        for item in sold_reader:
            item['selling_date']= convert_date_str2date(item['selling_date'])
            inventory_list.append(item)

        sold_items = [item for item in inventory_list if item['selling_date'] >= firstdate and item['selling_date'] <= seconddate]
        amount_items_sold = len(sold_items)
        items_sold_statement = f'between {firstdate} and {seconddate} you sold {amount_items_sold} items'
        revenue, expenses = 0, 0
        sold_items_report = []
        for item in sold_items:
            price = float(item['selling_price'])
            revenue += price
            select_item_for_report = f'{item['selling_date']}, {item['product']}, {item['selling_price']}euro'
            sold_items_report.append(select_item_for_report)
        revenue_statement = f'the revenue was: {revenue}euro'


        bought_list = []
        for item in bought_reader:
            item['buy_date'] = convert_date_str2date(item['buy_date'])
            bought_list.append(item)
        
        bought_items = [item for item in bought_list if item['buy_date'] >= firstdate and item['buy_date'] <= seconddate]
        bought_items_report = []
        for item in bought_items:
            price = float(item['buy_price'])
            expenses += price
            select_item_for_report = f'{item['buy_date']}, {item['product']}, {item['buy_price']}euro'
            bought_items_report.append(select_item_for_report)

        
        profit = revenue - expenses
        if profit > 0:
            profit_statement = f'your profit is {profit}euro!'
        elif profit == 0:
            profit_statement = f'you did not make any profit, nor loss'
        else: profit_statement = f'you made a loss of {profit}euro :('


    # create pdf
    text_lines_financial = [items_sold_statement, revenue_statement, profit_statement]    

    text_lines_sold_items = sold_items_report
    text_lines_bought_items = bought_items_report


    filename = f'financial_report_{month}_{year}.pdf'
    title = f'financial report {month} {year}'
    pdf = canvas.Canvas(filename, pagesize= (595,842))
    pdf.setTitle(title)
    

    pdf.setFont("Helvetica-Bold", 36)
    pdf.drawCentredString(300, 770, title)

    pdf.line(30, 710, 550, 710)

    

    text = pdf.beginText(40, 680)
    text.setFont("Courier", 12)
    text.setFillColor(colors.black)

    text.textLine('report summary:')
    for line in text_lines_financial:
        text.textLine(line)

    pdf.drawText(text)
    pdf.showPage()
    
    
    text = pdf.beginText(40, 780)
    text.setFont("Courier", 12)

    text.textLine('Bought items:')
    number_line = 0
    for line in text_lines_bought_items:
        number_line += 1
        if number_line > 50:
            text.textLine(line)
            pdf.drawText(text)
            pdf.showPage()
            text = pdf.beginText(40, 780)
            text.setFont("Courier", 12)
            number_line = 0
        text.textLine(line)


    pdf.drawText(text)
    pdf.showPage()
    
    
    text = pdf.beginText(40, 780)
    text.setFont("Courier", 12) 

    text.textLine('Sold_items:')
    for line in text_lines_sold_items:
        number_line += 1
        if number_line > 50:
            text.textLine(line)
            pdf.drawText(text)
            pdf.showPage()
            text = pdf.beginText(40, 780)
            text.setFont("Courier", 12)
            number_line = 0
        text.textLine(line)
    pdf.drawText(text)
    pdf.save()


# checks amount of products in stock vs the preferred amount in stock, and reports the amount of items that are below the preferred level
def check_inventory_vs_preferred_stock():
    fieldnames_preferred = ('product', 'amount_pref')
    with open('superpy/preferred_stock.csv', 'r', newline='') as preferred_csv: 
        preferred_reader = csv.DictReader(preferred_csv, fieldnames=fieldnames_preferred)
        preferred_stock_list = []
        for item in preferred_reader:
            preferred_stock_list.append(item)
    actual_stock = stock_inventory()  

    merged_dict = []
    for item_pr in preferred_stock_list:
        new_dict = item_pr.copy()
        new_dict.setdefault('amount_current', '0')
        for item_ac in actual_stock:
            if item_pr['product'] == item_ac['product']: 
                new_dict.update({'amount_current': item_ac['amount']})
        merged_dict.append(new_dict)

    for item in merged_dict: 
        amount_pref = int(item['amount_pref'])
        amount_current = int(item['amount_current'])
        if amount_current == 0:
            print(f'{item['product']} is out of stock completely')
        if amount_pref <= amount_current:
            print(f'{item['product']} is in stock')
        elif amount_pref > amount_current:
            missing_stock = amount_pref - amount_current
            print(f'The stock of {item['product']} is {missing_stock} units below the preffered level')



#CLI parser setup

parser = ArgumentParser(description = "this is your shop inventory traking and reporting tool",)
subparsers = parser.add_subparsers(dest= 'command')

# inventory change parsers
set_date_parser = subparsers.add_parser("set_date", help =  'use to change date in the system')
bought_parser = subparsers.add_parser("bought", help =  'use when a product has been bought')
sold_parser = subparsers.add_parser("sold", help =  'use when a product has been sold')
expired_parser = subparsers.add_parser("expired", help =  'use when checking for expired products in inventory')
stock_inventory_parser = subparsers.add_parser("stock_inventory", help =  'use when checking for stock of inventory')
product_inventory_parser = subparsers.add_parser("product_inventory", help =  'use when checking for products in inventory')
report_sales_parser = subparsers.add_parser("report_sales", help =  'use to report on sales for certain period')
monthly_report_parser = subparsers.add_parser("monthly_report", help= 'Creates monthly report on month of choice')
check_inventory_vs_preferred_stock_parser = subparsers.add_parser("check_inventory_vs_preferred_stock", help= 'use to receive feedback on stock levels of products in the store')

set_date_parser.add_argument('--advance_days', default = 0, type = int, help = 'set to amount of days of preferred advance in time')

# parser.add_parser("change_inventory", help= 'use when items are bought/sold or checked for expiry')')
bought_parser.add_argument('product', type = str, help = 'define product type')
bought_parser.add_argument('price', type = float, help = 'buying/selling price')
bought_parser.add_argument('expire_date', type = str, help = 'expiry date of product in yyyy-mm-dd format')
bought_parser.add_argument('--amount', default = 1, type = int, help = 'amount of items bought')

sold_parser.add_argument('product', type=str, help= 'define product type')
sold_parser.add_argument('price', type=float, help= 'selling price')
sold_parser.add_argument('--amount', default = 1, type = int, help = 'amount of items sold')

report_sales_parser.add_argument('first_date', type=str, help = 'date in yyyy-mm-dd format')
report_sales_parser.add_argument('second_date', type=str, help = 'date in yyyy-mm-dd format')

monthly_report_parser.add_argument('month', type = int, help= 'enter month number')
monthly_report_parser.add_argument('--year', type = int, default = 2026, help = 'enter the year, 2026 is set as default')

# parse arguments  
args = parser.parse_args()

if args.command == "bought":
    change = bought_item(args.product, args.price, args.expire_date, args.amount)
    print(f'you bought {args.amount} units of {args.product} for {args.price} euro per unit')
elif args.command == 'sold':
    change = sold_item(args.product, args.price, args.amount) 
    print(f'you sold {args.amount} units of {args.product} for {args.price} euro per unit')
elif args.command == 'expired':
    change = expired_items()
elif args.command == 'stock_inventory':
    stock_inventory_list = stock_inventory()
elif args.command == 'product_inventory':
    stock_product_list = products_inventory()
elif args.command == 'report_sales':
    reporting_of_sales = report_sales(args.first_date, args.second_date)
elif args.command == 'monthly_report':
    monthly_report_parser == create_monthly_report(args.month, args.year)
elif args.command == 'check_inventory_vs_preferred_stock':
    check_inventory_vs_preferred_stock_parser == check_inventory_vs_preferred_stock()
elif args.command == 'set_date':
    set_date2(args.advance_days)


if __name__ == "__main__":
    main()

setted_date = read_date_from_file()
print(f'system date = {setted_date}')
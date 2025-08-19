
print('_'*135)
print('GARIBOWALA TAAJ HOTEL' .center(100,' '))
print('_'*135)
items={1:{'name':'poha','price':20},2:{'name':'tea','price':10},3:{'name':'idli','price':30}
,4:{'name':'dosa','price':35},5:{'name':'vadapaav','price':25},6:{'name':'coffee','price':45}}

cart=[]

def show_menu():
    print("\n========== GARIBOWALA TAAJ HOTEL ==========")
    print("ID | Item    |Price   |")
    print('_'*135)

    for key,val in items.items():
        print(f" {key:<2} | {val['name']:<12} | ₹{val['price']}")
        print('_'*135)

def add_to_cart():
    try:
        item_id=int(input(" Enter Item Id to add items:--"))
        if item_id not in items:
            print("YOU HAVE ENTER INVALID ITEM ID, PLEASE CORRECT IT  ....")
            return
        quantity=int(input("enter quantity which you want:---"))
        cart.append({"name":items[item_id]["name"], "price":items[item_id]["price"], "quantity":quantity})
        print(f"✅ {items[item_id]['name']} (x{quantity}) added to cart.")
    except ValueError:
        print("ENTER VALID NUMBER...")


def generate_bill():
    if not cart:
        print("YOUR CART IS EMPTY, ADD IN CART FIRST...")
        return
    print("\n========== BILL RECEIPT ==========")
    print("Item    |        Qty |  Price |  Total")
    print("-----------------------------------")

    total=0
    for c in cart:
        item_total = c["price"]*c["quantity"]
        total += item_total
        print(f"{c['name']:<15} {c['quantity']:<5} {c['price']:<7} {item_total}")

        tax = total * 0.05
        grand_total = total + tax


        print('_'*135)
        print(f"subtotal: Rs{total}")
        print(f"GST (5%): Rs{round(tax,2)}")
        print(f"grand_total: Rs{round(grand_total,2)}")
        print("THANK YOU FOR VISITNG GARIBOWALA TAJ HOTEL..")
        print('='*135)

while True:
    print('HOTEL BILLING SYSTEM' .center(100,' ')) 
    print('='*135)
    print("1.  show menu ")
    print("2. add items in cart ")
    print("3. generate bill ")
    print("4. exit ")

    choice=input("ENTER YOUR CHOICE:-- ")

    if choice== "1":
        show_menu()

    elif choice== "2":
        add_to_cart()

    elif choice== "3":
        generate_bill()

    elif choice== "4":
        print("EXITING .. THANK YOU")

        break
    else:
        print("ENTER VALID CHOICE..")            








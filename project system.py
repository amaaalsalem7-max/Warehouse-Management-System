inventory = [{"id": 1, "name": "laptop", "price": 15000, "quantity": 5}, {"id": 2, "name": "mouse", "price": 200, "quantity": 20}]

def add_item(id, name, price, quantity):
    NEW_item = {"id": id, "name": name, "price": price, "quantity": quantity}
    inventory . append(NEW_item)
    print(f"Item {name} added successfully!")

def show_item():
    print("\n--- current inventory report ---")
    for item in inventory:
        print(f"id: {item['id']} | name: {item['name']} | price: {item['price']} | quantity: {item['quantity']}")

while True:
    print("\n--- warehouse management system ---")
    print("1. add new item")
    print("2. show inventory")
    print("3. exit")

    choice = input("enter your choice (1-3): ")

    if choice == '1':
        id = int(input("enter item id: "))
        name = input("enter item name: ")
        price = float(input("enter price: "))
        quantity = int(input("enter quantity: "))

        add_item(id, name, price, quantity)

    elif choice == '2':
        show_item()

    elif choice == '3':
        print("exiting system. goodbye!")
        break
    else:
        print("invalid choice, please try again.")
                             
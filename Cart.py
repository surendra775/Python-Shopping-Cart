products = {
    'Milk': 30,
    'Bread': 50,
    'Butter': 40,
    'Cheese': 50,
}


def quantity():
    item_quantity = 0
    while item_quantity <= 0:
        try:
            item_quantity = int(input('Enter the quantity you want: '))
        except ValueError:
            print('Enter the quantity more than 0')

    return item_quantity


def user(cart_list):
    for item, price in products.items():
        print(item, '-', price)

    item_name = input('Enter the item you want: ')
    if item_name.lower() not in products:
        print('Sorry, Item not available!')
        return False
    else:
        item_quantity = quantity()

    cost = products[item_name.lower()]
    item_total = item_quantity * cost
    cart_list.append((item_name, item_quantity, cost, item_total))
    return True


def remove_items(cart_list):
    item_remove = input('Enter the item you want to remove: ')
    for item in cart_list:
        if item_remove.lower() == item[0]:
            cart_list.remove(item)
            print('Item removed.')
            break


def update_quantity(cart_list):
    item_update = input('Enter the item you want to update: ')
    for position, item in enumerate(cart_list):
        if item_update.lower() == item[0]:
            update_number = 0
            while update_number <= 0:
                try:
                    update_number = int(input('Update quantity: '))
                except ValueError:
                    print('Enter only numbers.')
            item_total = item[2] * update_number
            new_tuple = item[0], update_number, item[2], item_total
            print('Quantity updated successfully!')
            cart_list[position] = new_tuple
            break

    else:
        print('Item not found!')


def display_cart(cart_list):
    print('Your Cart: ')
    if not cart_list:
        print('No items in the cart!')
    else:
        for item, qnt, price, total in cart_list:
            print(f'{item} - {qnt}(items) * {price}(price) = {total}')


def cart():
    cart_list = []
    more_items = 'yes'
    while more_items.lower() == 'yes':
        user(cart_list)
        display_cart(cart_list)

        if cart_list:
            quantity_update = input('Want to update quantity, yes/no: ')
            if quantity_update == 'yes':
                update_quantity(cart_list)

            remove_item = input('Want to remove any item, yes/no: ')
            if remove_item == 'yes':
                remove_items(cart_list)

        else:
            print('Cart is empty. Update and remove options are not available')

        more_items = input('Want to add more items, yes/no: ')
    display_cart(cart_list)

    grand_total = 0

    for bill in cart_list:
        grand_total += bill[3]

    print('Grand Total:', grand_total)


cart()

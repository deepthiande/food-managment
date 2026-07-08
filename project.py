print("1.admin")
print("2.user")

restaurant = ["1.mehfil", "2.pizza hut", "3.shahghouse"]

menu_name1 = ["chicken biryani", "mutton biryani", "shawarma"]
menu_price1 = [250, 270, 120]
menu_quantity1 = [20, 30, 60]
menu_spl1 = [300, 310, 150]

menu_name2 = ["margharetta pizza", "pepperoni", "cheese pizza"]
menu_price2 = [150, 250, 200]
menu_quantity2 = [100, 200, 25]
menu_spl2 = [200, 270, 230]

menu_name3 = ["butter chicken", "mutton paya", "grill chicken"]
menu_price3 = [300, 150, 370]
menu_quantity3 = [20, 30, 50]
menu_spl3 = [350, 170, 400]

user_details = []
user_list = []
phoneno_list = []
profit = 0
is_loginsuccessful = False

while True:
    cart1 = []
    cart2 = []
    cart3 = []
    q_cart1 = []
    q_cart2 = []
    q_cart3 = []
    rating=['4.1','3.9','4.5']

    ch = int(input("enter the choice: "))

    # ===================== USER =====================
    if ch == 2:
        print(f"{'Restaurant Names':<25}{'Rating':>10}")
        print("-" * 35)

        for index, (i, j) in enumerate(zip(restaurant, rating), start=1):
            print(f"{str(index)+'. '+i:<25}{j:>10}")
        total_price = 0
        ch1 = int(input("enter the restaurant name: "))

        # ---------- MEHFIL ----------
        if ch1 == 1:
            print(f"{'Item Names':<25}{'Price':>10}")
            print("-" * 35)

            for item, price in zip(menu_name1,menu_price1):
                print(f"{item:<25}{price:>10}")
            while True:
                cart_ch1= input("do you want to perform cart operations(yes/no): ")
                if cart_ch1== 'yes':
                    print("1.Add item to cart")
                    print("2.Remove item frobreakm cart")
                    print("3.Update cart")
                    print("4.View Cart")
                    print("5.Billing")
                    print("6.Exit")
                    ch_item = int(input("enter choice to cart: "))

                    if ch_item == 1:
                        item = input("enter item name: ")
                        if item not in menu_name1:
                            print("item is not available")
                        elif item in menu_name1:
                            qun = int(input("enter quantity that you want: "))
                            idx = menu_name1.index(item)
                            if qun <= menu_quantity1[idx]:
                                cart1.append(item)
                                q_cart1.append(qun)
                                menu_quantity1[idx] -= qun
                                profit += (menu_spl1[idx] - menu_price1[idx]) * qun
                                total_price += menu_spl1[idx] * qun
                                print("Items added successfully")
                            else:
                                print("Sorry, not enough stock available")

                    elif ch_item == 2:
                        item = input("Enter item name you want to remove: ")
                        if item in cart1:
                            idx = cart1.index(item)
                            qun = q_cart1[idx]
                            stock_idx = menu_name1.index(item)
                            menu_quantity1[stock_idx] += qun
                            profit -= (menu_spl1[stock_idx] - menu_price1[stock_idx]) * qun
                            total_price -= menu_spl1[stock_idx] * qun
                            cart1.pop(idx)
                            q_cart1.pop(idx)
                            print("removed", cart1)
                        else:
                            print("item not found in cart")

                    elif ch_item == 3:
                        print("your current cart:", cart1)
                        old_item = input("enter item you want to replace: ")
                        if old_item in cart1:
                            new_item = input("enter new item name: ")
                            if new_item in menu_name1:
                                old_idx = menu_name1.index(old_item)
                                total_price -= menu_spl1[old_idx]
                                profit -= (menu_spl1[old_idx] - menu_price1[old_idx])
                                new_idx = menu_name1.index(new_item)
                                total_price += menu_spl1[new_idx]
                                profit += (menu_spl1[new_idx] - menu_price1[new_idx])
                                cart_idx = cart1.index(old_item)
                                cart1[cart_idx] = new_item
                                print("item updated successfully")
                                print("updated cart:", cart1)
                            else:
                                print("new item not available in menu")
                        else:
                            print("item not found in cart")

                    elif ch_item == 4:
                        if len(cart1) == 0:
                            print("Your Cart is empty")
                        else:
                            print(f"{'Item Name':<25}{'Quantity':>10}")
                            print("-" * 35)
                            for item, qty in zip(cart1, q_cart1):
                                print(f"{item:<25}{qty:>10}")

                    elif ch_item == 5:
                        print("-" * 20, "Billing", "-" * 20)
                        username = input("enter your good name please: ")
                        location = input("enter your location: ")
                        if username.isdigit():
                            print("Error: Username must contain only letters")
                        else:
                            while True:
                                s = 10
                                phno = input("Enter your phone number: ")
                                if not phno.isdigit():
                                    print("Error: please enter valid number")
                                elif len(phno) < s:
                                    print("Error: Mobile number too short")
                                elif len(phno) > s:
                                    print("Error: Mobile number too long")
                                elif phno[0] in ['1', '2', '3', '4', '5']:
                                    print("Error: Phone number cannot start with 1,2,3,4,5")
                                else:
                                    user_list += [username]
                                    phoneno_list += [phno]
                                    sum_sp = 0
                                    for i in range(len(q_cart1)):
                                        total = q_cart1[i] * menu_spl1[i]
                                        sum_sp += total
                                        print(f"{cart1[i]:<25}{total:>15}")
                                    print("-" * 40)
                                    discount = sum_sp * 0.1
                                    print(f"{'Grand Total':<25}{sum_sp:>15}")
                                    print(f"{'After 10% Discount':<25}{sum_sp-discount:>15}")
                                    user_details.append(username)
                                    user_details.append(location)
                                    user_details.append(phno)
                                    user_details.append(restaurant[0])
                                    print("Order placed!")
                                    break

                    elif ch_item == 6:
                        break

                elif cart_ch1 == 'no': 
                    print("Exiting cart")
                    break
                else:
                    print("please enter yes or no")

        # ---------- PIZZA HUT ----------
        elif ch1 == 2:
            print(f"{'Item Names':<25}{'Price':>10}")
            print("-" * 35)

            for item, price in zip(menu_name2,menu_price2):
                print(f"{item:<25}{price:>10}")

            while True:
                cart_ch2 = input("do you want to perform cart operations(yes/no): ")
                if cart_ch2=="yes":
                    print("1.Add item to cart")
                    print("2.Remove item from cart")
                    print("3.Update cart")
                    print("4.View Cart")
                    print("5.Billing")
                    print("6.Exit")
                    ch_item = int(input("enter choice to cart: "))

                    if ch_item == 1:
                        print("-" * 20, "adding items to cart", "-" * 20)
                        item = input("enter item name: ")
                        if item not in menu_name2:
                            print("item is not available")
                        elif item in menu_name2:
                            qun = int(input("enter quantity that you want: "))
                            idx = menu_name2.index(item)
                            if qun <= menu_quantity2[idx]:
                                cart2.append(item)
                                q_cart2.append(qun)
                                menu_quantity2[idx] -= qun
                                profit += (menu_spl2[idx] - menu_price2[idx]) * qun  
                                total_price += menu_spl2[idx] * qun
                                print("Items added successfully")
                                
                            else:
                                print("Sorry, not enough stock available")

                    elif ch_item == 2:
                        print("-" * 20, "removing items from cart", "-" * 20)
                        item = input("Enter item name you want to remove: ")
                        if item in cart2:
                            idx = cart2.index(item)
                            qun = q_cart2[idx]
                            stock_idx = menu_name2.index(item)
                            menu_quantity2[stock_idx] += qun
                            profit -= (menu_spl2[stock_idx] - menu_price2[stock_idx]) * qun
                            total_price -= menu_spl2[stock_idx] * qun
                            cart2.pop(idx)
                            q_cart2.pop(idx)
                            print("removed", cart2)
                    elif ch_item==3:
                        print("your current cart:", cart1)
                        old_item = input("enter item you want to replace: ")
                        if old_item in cart1:
                            new_item = input("enter new item name: ")
                            if new_item in menu_name2:
                        # remove old item price and profit
                                old_idx = menu_name2.index(old_item)
                                total_price -= menu_spl2[old_idx]
                                profit -= (menu_spl2[old_idx] - menu_price2[old_idx])
                        # add new item price and profit
                                new_idx = menu_name2.index(new_item)
                                total_price += menu_spl2[new_idx]
                                profit += (menu_spl2[new_idx] - menu_price2[new_idx])
                        # update cart
                                cart_idx = cart2.index(old_item)
                                cart2[cart_idx] = new_item
                                print("item updated successfully")
                                print("updated cart:", cart2)
                            else:
                                print("new item not available in menu")
                        else:
                            print("item not found in cart")
                    elif ch_item==4:
                        if len(cart2)==0:
                            print("Your Cart is empty")
                        else:
                            print(f"{'Item Name':<25}{'Quantity':>10}")
                            print("-" * 35)

                            for item, qty in zip(cart2, q_cart2):
                                print(f"{item:<25}{qty:>10}")

                    elif ch_item == 5:
                        print("-" * 20, "Billing", "-" * 20)
                        username = input("enter your good name please: ")
                        location = input("enter your location: ")
                        if username.isdigit():
                            print("Error: Username must contain only letters")
                        else:
                            s = 10
                            phno = input("Enter your phone number: ")
                            if not phno.isdigit():
                                print("Error: please enter valid number")
                            elif len(phno) < s:
                                print("Error: Mobile number too short")
                            elif len(phno) > s:
                                print("Error: Mobile number too long")
                            elif phno[0] in ['1', '2', '3', '4', '5']:
                                print("Error: Phone number cannot start with 1,2,3,4,5")
                            else:
                                user_list += [username]
                                phoneno_list += [phno]
                                sum_sp = 0
                                print(f"{'Item Name':<25}{'Total Price':>15}")
                                print("-" * 40)
                                for i in range(len(q_cart2)):
                                    total = q_cart2[i] * menu_spl2[i]
                                    sum_sp += total
                                    print(f"{cart2[i]:<25}{total:>15}")
                                print("-" * 40)

                                discount = sum_sp * 0.1
                                print(f"{'Grand Total':<25}{sum_sp:>15}")
                                print(f"{'After 10% Discount':<25}{sum_sp-discount:>15}")
                                user_details.append(username)
                                user_details.append(location)
                                user_details.append(phno)
                                user_details.append(restaurant[1])
                                print("Order placed!")
                                break

                    elif ch_item == 6:
                        break
                elif cart_ch2 == 'no': 
                    print("Exiting cart")
                    break
                else:
                    print("please enter yes or no")

        # ---------- SHAHGHOUSE ----------
        elif ch1 == 3:
            print(f"{'Item Names':<25}{'Price':>10}")
            print("-" * 35)

            for item, price in zip(menu_name3,menu_price3):
                print(f"{item:<25}{price:>10}")

            while True:
                cart_ch3 = input("do you want to perform cart operations(yes/no): ")
                if cart_ch3=="yes":
                    print("1.Add item to cart")
                    print("2.Remove item from cart")
                    print("3.Update cart")
                    print("4.View Cart")
                    print("5.Billing")
                    print("6.Exit")
                    ch_item = int(input("enter choice to cart: "))

                    if ch_item == 1:
                        print("-" * 20, "Adding items to cart", "-" * 20)
                        item = input("enter item name: ")
                        if item not in menu_name3:
                            print("item is not available")
                        elif item in menu_name3:
                            qun = int(input("enter quantity that you want: "))
                            idx = menu_name3.index(item)
                            if qun <= menu_quantity3[idx]:
                                cart3.append(item)
                                q_cart3.append(qun)
                                menu_quantity3[idx] -= qun
                                profit += (menu_spl3[idx] - menu_price3[idx]) * qun  
                                total_price += menu_spl3[idx] * qun
                                print("Items in the cart", "-" * 5, cart3)
                                print("Quantity of items", q_cart3)
                            else:
                                print("Sorry, not enough stock available")

                    elif ch_item == 2:
                        print("-" * 20, "removing items from cart", "-" * 20)
                        item = input("Enter item name you want to remove: ")
                        if item in cart3:
                            idx = cart3.index(item)
                            qun = q_cart3[idx]
                            stock_idx = menu_name3.index(item)
                            menu_quantity3[stock_idx] += qun
                            profit -= (menu_spl3[stock_idx] - menu_price3[stock_idx]) * qun
                            total_price -= menu_spl3[stock_idx] * qun
                            cart3.pop(idx)
                            q_cart3.pop(idx)
                            print("removed", cart3)
                    elif ch_item==3:
                        print("your current cart:", cart1)
                        old_item = input("enter item you want to replace: ")
                        if old_item in cart3:
                            new_item = input("enter new item name: ")
                            if new_item in menu_name3:
                        # remove old item price and profit
                                old_idx = menu_name3.index(old_item)
                                total_price -= menu_spl3[old_idx]
                                profit -= (menu_spl3[old_idx] - menu_price3[old_idx])
                        # add new item price and profit
                                new_idx = menu_name3.index(new_item)
                                total_price += menu_spl3[new_idx]
                                profit += (menu_spl3[new_idx] - menu_price3[new_idx])
                        # update cart
                                cart_idx = cart3.index(old_item)
                                cart3[cart_idx] = new_item
                                print("item updated successfully")
                                print("updated cart:", cart3)
                            else:
                                print("new item not available in menu")
                        else:
                            print("item not found in cart")
                    elif ch_item==4:
                        if len(cart3)==0:
                            print("Your Cart is empty")
                        else:
                            print(f"{'Item Name':<25}{'Quantity':>10}")
                            print("-" * 35)

                            for item, qty in zip(cart3, q_cart3):
                                print(f"{item:<25}{qty:>10}")


                    elif ch_item == 5:
                        print("-" * 20, "Billing", "-" * 20)
                        username = input("enter your good name please: ")
                        location = input("enter your location: ")
                        if username.isdigit():
                            print("Error: Username must contain only letters")
                        else:
                            s = 10
                            phno = input("Enter your phone number: ")
                            if not phno.isdigit():
                                print("Error: please enter valid number")
                            elif len(phno) < s:
                                print("Error: Mobile number too short")
                            elif len(phno) > s:
                                print("Error: Mobile number too long")
                            elif phno[0] in ['1', '2', '3', '4', '5']:
                                print("Error: Phone number cannot start with 1,2,3,4,5")
                            else:
                                user_list += [username]
                                phoneno_list += [phno]
                                sum_sp = 0
                                for i in range(len(q_cart3)):
                                    total = q_cart3[i] * menu_spl3[i]
                                    sum_sp += total
                                    print(f"{cart3[i]:<25}{total:>15}")
                                print("-" * 40)
                                discount = sum_sp * 0.1
                                print(f"{'Grand Total':<25}{sum_sp:>15}")
                                print(f"{'After 10% Discount':<25}{sum_sp-discount:>15}")
                                user_details.append(username)
                                user_details.append(location)
                                user_details.append(phno)
                                user_details.append(restaurant[2])
                                print("Order placed!")
                                break

                    elif ch_item == 6:
                        break
                elif cart_ch2 == 'no': 
                    print("Exiting cart")
                    break
                else:
                    print("please enter yes or no")


        else:
            print("enter valid restaurant name")

    # ===================== ADMIN LOGIN =====================
    elif ch == 1:
        is_loginsuccessful = False
        user_name = "admin"
        password = "1234"
        username = input("enter username: ")
        password1 = input("enter password: ")
        if user_name == username and password == password1:
            is_loginsuccessful = True
            print("login successfully")
            break
        else:
            print("incorrect password")

print("-" * 20, "ADMIN", "-" * 20)

if is_loginsuccessful == True:
    print(f"{'Restaurant Names':<25}{'Rating':>10}")
    print("-" * 35)
    for index, (i, j) in enumerate(zip(restaurant, rating), start=1):
        print(f"{str(index)+'. '+i:<25}{j:>10}")
    while True:
        print("1.Add item")
        print("2.Update item")
        print("3.Pop item")
        print("4.View items")
        print("5.Profit")
        print("6.Report")
        print("7.User Details")
        print("8.Menu")
        print("9.Exit")

        admin_ch = int(input("Enter choice: "))
        res_ch =int(input("Enter restaurant choice: "))

        # ---------- MEHFIL ADMIN ----------
        if res_ch == 1:
            if admin_ch == 1:
                item = input("Enter new item: ")
                cp = int(input("Enter cost price: "))
                sp = int(input("Enter selling price: "))
                qty = int(input("Enter quantity: "))
                menu_name1.append(item)
                menu_price1.append(cp)
                menu_spl1.append(sp)
                menu_quantity1.append(qty)
                print("Items added successfullyy")

            elif admin_ch == 2:
                new_item = input("Enter new item: ")
                c_p = int(input("Enter updated cost price: "))
                s_p = int(input("Enter updated selling price: "))
                qty = int(input("Enter updated quantity: "))
                if new_item in menu_name1:
                    idx = menu_name1.index(new_item)
                    menu_name1[idx] = new_item
                    menu_spl1[idx]=s_p
                    menu_price1[idx]=c_p
                    menu_quantity1[idx]=qty
 
                    print("Item updated successfully")
                else:
                    print("Item not found")
                for item, cp, sp, qty in zip(menu_name1, menu_price1, menu_spl1, menu_quantity1):
                    print(f"{item:<25}{cp:>12}{sp:>12}{qty:>12}")

            elif admin_ch == 3:
                item = input("Enter item to remove: ")
                if item in menu_name1:
                    menu_name1.remove(item)
            
                item_cost=int(input("enter the cost: "))
                if item_cost in menu_price1:
                    menu_price1.remove(item_cost)
                item_sp=int(input("enter the selling price: "))
                if item_sp in menu_spl1:
                    menu_spl1.remove(item_sp)
                item_qty=int(input("enter the quantity: "))
                if item_qty in menu_quantity1:
                    menu_quantity1.remove(item_qty)
                    print("Item removed")
                else:
                    print("Item not found")
                print(menu_name1)
            elif admin_ch==4:
                print(menu_name1)
                print(menu_price1)
                print(menu_spl1)
                print(menu_quantity1)

            elif admin_ch == 5:
                print("\n-----------PROFIT-----------")
                print(f"{'Total Profit':<20}: {profit}")
            elif admin_ch == 6:
                print("\n----------------REPORT----------------")
                print(f"{'Item Name':<25}{'Cost Price':>12}{'Sell Price':>12}{'Quantity':>12}")
                print("-" * 61)

                for item, cp, sp, qty in zip(menu_name1, menu_price1, menu_spl1, menu_quantity1):
                    print(f"{item:<25}{cp:>12}{sp:>12}{qty:>12}")

            elif admin_ch == 7:
                print("------USER DETAILS------")
                if len(user_details) == 0:
                    print("No orders placed")
                else:
                    print(f"{'Item Name':<25}{'Selling Price':>15}{'Quantity':>12}")
                    print("-" * 52)

                    for item, sp, qty in zip(menu_name1, menu_spl1, menu_quantity1):
                        print(f"{item:<25}{sp:>15}{qty:>12}")

            elif admin_ch == 8:
                print(f"{'Item Name':<25}{'Selling Price':>15}{'Quantity':>12}")
                print("-" * 52)

                for item, sp, qty in zip(menu_name1, menu_spl1, menu_quantity1):
                    print(f"{item:<25}{sp:>15}{qty:>12}")

            elif admin_ch == 9:
                print("Exited")
                break
            else:
                print("Invalid choice")

        # ---------- PIZZA HUT ADMIN ----------
        elif res_ch == 2:
            if admin_ch == 1:
                item = input("Enter new item: ")
                cp = int(input("Enter cost price: "))
                sp = int(input("Enter selling price: "))
                qty = int(input("Enter quantity: "))
                menu_name2.append(item)
                menu_price2.append(cp)
                menu_spl2.append(sp)
                menu_quantity2.append(qty)

            elif admin_ch == 2:
                new_item = input("Enter new item: ")
                c_p = int(input("Enter updated cost price: "))
                s_p = int(input("Enter updated selling price: "))
                qty = int(input("Enter updated quantity: "))
                if new_item in menu_name2:
                    idx = menu_name2.index(new_item)
                    menu_name2[idx] = new_item
                    menu_spl2[idx]=s_p
                    menu_price2[idx]=c_p
                    menu_quantity2[idx]=qty
 
                    print("Item updated successfully")

            elif admin_ch == 3:
                item = input("Enter item to remove: ")
                if item in menu_name2:
                    menu_name2.remove(item)
                item_cost=int(input("enter the cost: "))
                if item_cost in menu_price2:
                    menu_price2.remove(item_cost)
                item_sp=int(input("enter the selling price: "))
                if item_sp in menu_spl2:
                    menu_spl2.remove(item_sp)
                item_qty=int(input("enter the quantity: "))
                if item_qty in menu_quantity2:
                    menu_quantity2.remove(item_qty)
                    print("Item removed")
                else:
                    print("Item not found")
                print(menu_name2)
            elif admin_ch==4:
                print(menu_name2)
                print(menu_price2)
                print(menu_spl2)
                print(menu_quantity2)
                

            elif admin_ch == 5:
                print("\n-----------PROFIT-----------")
                print(f"{'Total Profit':<20}: {profit}")

            elif admin_ch == 6:
                print("\n----------------REPORT----------------")
                print(f"{'Item Name':<25}{'Cost Price':>12}{'Sell Price':>12}{'Quantity':>12}")
                print("-" * 61)

                for item, cp, sp, qty in zip(menu_name2, menu_price2, menu_spl2, menu_quantity2):
                    print(f"{item:<25}{cp:>12}{sp:>12}{qty:>12}")

            elif admin_ch == 7:
                print("------USER DETAILS------")
                if len(user_details) == 0:
                    print("No orders placed")
                else:
                    print(f"{'Item Name':<25}{'Selling Price':>15}{'Quantity':>12}")
                    print("-" * 52)

                    for item, sp, qty in zip(menu_name2, menu_spl2, menu_quantity2):
                        print(f"{item:<25}{sp:>15}{qty:>12}")


            elif admin_ch == 8:
                print(f"{'Item Name':<25}{'Selling Price':>15}{'Quantity':>12}")
                print("-" * 52)

                for item, sp, qty in zip(menu_name2, menu_spl2, menu_quantity2):
                    print(f"{item:<25}{sp:>15}{qty:>12}")

            elif admin_ch == 9:
                print("Exited")
                break
            else:
                print("Invalid choice")

        # ---------- SHAHGHOUSE ADMIN ----------
        elif res_ch == 3:
            if admin_ch == 1:
                item = input("Enter new item: ")
                cp = int(input("Enter cost price: "))
                sp = int(input("Enter selling price: "))
                qty = int(input("Enter quantity: "))
                menu_name3.append(item)
                menu_price3.append(cp)
                menu_spl3.append(sp)
                menu_quantity3.append(qty)
                print(menu_name3)

            elif admin_ch == 2:
                new_item = input("Enter new item: ")
                c_p = int(input("Enter updated cost price: "))
                s_p = int(input("Enter updated selling price: "))
                qty = int(input("Enter updated quantity: "))
                if new_item in menu_name3:
                    idx = menu_name3.index(new_item)
                    menu_name3[idx] = new_item
                    menu_spl3[idx]=s_p
                    menu_price3[idx]=c_p
                    menu_quantity3[idx]=qty
 
                    print("Item updated successfully")

            elif admin_ch == 3:
                item = input("Enter item to remove: ")
                if item in menu_name3:
                    menu_name3.remove(item)
                item_cost=int(input("enter the cost: "))
                if item_cost in menu_price3:
                    menu_price3.remove(item_cost)
                item_sp=int(input("enter the selling price: "))
                if item_sp in menu_spl3:
                    menu_spl3.remove(item_sp)
                item_qty=int(input("enter the quantity: "))
                if item_qty in menu_quantity3:
                    menu_quantity3.remove(item_qty)
                    print("Item removed")
                   
                else:
                    print("Item not found")
                print(menu_name3)
            elif admin_ch==4:
                print(menu_name3)
                print(menu_price3)
                print(menu_spl3)
                print(menu_quantity3)

            elif admin_ch == 5:
                print("\n-----------PROFIT-----------")
                print(f"{'Total Profit':<20}: {profit}")

            elif admin_ch == 6:
                print("\n----------------REPORT----------------")
                print(f"{'Item Name':<25}{'Cost Price':>12}{'Sell Price':>12}{'Quantity':>12}")
                print("-" * 61)

                for item, cp, sp, qty in zip(menu_name3, menu_price3, menu_spl3, menu_quantity3):
                    print(f"{item:<25}{cp:>12}{sp:>12}{qty:>12}")

            elif admin_ch == 7:
                print("------USER DETAILS------")
                if len(user_details) == 0:
                    print("No orders placed")
                else:
                    print(f"{'Item Name':<25}{'Selling Price':>15}{'Quantity':>12}")
                    print("-" * 52)

                    for item, sp, qty in zip(menu_name3, menu_spl3, menu_quantity3):
                        print(f"{item:<25}{sp:>15}{qty:>12}")
            elif admin_ch == 8:
                print(f"{'Item Name':<25}{'Selling Price':>15}{'Quantity':>12}")
                print("-" * 52)

                for item, sp, qty in zip(menu_name3, menu_spl3, menu_quantity3):
                    print(f"{item:<25}{sp:>15}{qty:>12}")

            elif admin_ch == 9:
                print("Exited")
                break
            else:
                print("Invalid choice")

        else:
            print("enter valid restaurant name")

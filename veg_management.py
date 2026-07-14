#mini project

veg=['brinjal','carrot','beetroot','capsicum','spinach','cucumber','keera','potato','tomato','ladysfinger']
quantity = [15,6,9,11,13,5,10,12,25,4]
quantity1 = [15,6,9,11,13,5,10,12,25,4]
price = [25,34,75,31,52,25,34,19,22,34]
cp = [21,38,71,30,55,19,30,18,20,29]
user_name = []
user_ph = []

while True:
    views = int(input("enter a number for views(1.owner 2.user 3.done):"))
    if views == 3:
        print("enter a valid number")
        break
    elif views == 1:
        count = 0
        while True:
            count = count + 1
            if count <= 3:
                password = input("enter password:")
                if password == "nitya@1":
                    print("welcome Owner...!")
                    print("veg name"," " * 3,"quantity"," " * 3,"selling price"," "*3,"cost price")
                    for data in zip(veg,quantity,price,cp):
                                print(f'{data[0]:<15}{data[1]:<14}{data[2]:<18}{data[3]:<4}rupees')
                    while True:
                        ch = int(input("enter a number(1.add 2.update 3.remove 4.view inventory 5.veiw user details 6.report 7.total revenue itemized profit report 8.exit):"))
                        
                        if ch == 1:
                            while True:
                                ch = int(input("enter a number(1.add,2.done):"))
                                if ch == 2:
                                    break
                                elif ch == 1:
                                    vegetable = input("enter a veg name:")
                                    if vegetable in veg:
                                        print("bossu! vegetable is already existed")
                                    else:
                                        quant = float(input("enter how many kgs:"))
                                        price_kg = int(input("enter selling price:"))
                                        cost_price = int(input("enter cost price:"))
                                                                                        
                                        veg.append(vegetable)
                                        quantity.append(quant)
                                        quantity1.append(quant)
                                        price.append(price_kg)
                                        cp.append(cost_price)
                                        print("successfully added")
                                    
                        elif ch == 2:
                            while True:
                                ch = int(input("enter a number(1.update,2.done):"))
                                if ch == 2:
                                    break       
                                elif ch == 1:
                                    op = int(input("enter a number(update(1.veg,2.quantity,3.price,4.costprice)5.done):"))
                                    if op == 5:
                                        break
                                    elif op == 1:
                                        index = int(input("enter a index number:"))
                                        veg[index] = input("enter a veg name:")
                                    elif op == 2:
                                        index = int(input("enter a index number:"))
                                        quantity[index] = float(input("enter no of kgs:"))
                                    elif op == 3:
                                        index = int(input("enter a index number:"))
                                        price[index] =int(input("enter selling price:"))
                                    else:
                                        index = int(input("enter a index number:"))
                                        cp[index] = int(input("enter cost price:"))
                                    print("sucessfully updated")
                                    
                        elif ch == 3:
                            while True:
                                ch = int(input("enter a number(1.remove,2.done):"))
                                if ch == 2:
                                    break
                                elif ch == 1:
                                    item = input("enter a veg name:")
                                    if item in veg:
                                        idx = veg.index(item)
                                        del veg[idx]
                                        del quantity[idx]
                                        del price[idx]
                                        del cp[idx]
                                        print("sucessfully deleted")
                                    else:
                                        print(item,"is not found in veg list")
                        elif ch == 4: 
                            print("*"*5,"inventory","*"*5)
                            for data in zip(veg,quantity1,quantity,price,cp):
                                print(f'item:{data[0]:<10}quantity:{data[1]:<5}quantity:{data[2]:<5}price:{data[3]:<5}cp:{data[3]:<5}rupees')
                                            
                        elif ch == 5:
                            print("*"*3,"view user details","*"*3)
                            for data in zip(user_name,user_ph):
                                print(f'name:{data[0]:<10}ph.no:{data[1]:<5}')
                                                     
                        elif ch == 6:  
                            print("-"*10,"report","-"*10)
                            for i in veg:
                                idx = veg.index(i)
                                print(i,quantity1[idx] - quantity[idx],"kgs")
                     
                        elif ch == 7:                        
                            print("-"*10,"total revenue itemised profit report","-"*10)
                            for i in veg:
                                idx = veg.index(i)
                                if price[idx] - cp[idx] > 0:
                                    print(i,"profit",(price[idx]- cp[idx])*(quantity1[idx] - quantity[idx]))
                                elif price[idx] - cp[idx] > 0:
                                    print("no profit and no loss")
                                else:
                                    print(i,"loss",(cp[idx]-price[idx])*(quantity1[idx] - quantity[idx]))
                                            
                        else:
                            break
                    break
                
                else:
                     print("wrong password")
                        
            else:
                print("invalid user")
                break
            
        ch = input("do you want to close the shop(yes / no):")
        if ch == 'no':
            continue
        else:
            print("close the shop")
            break
            
    elif views == 2:
        print("welcome User....!")
        print("veg items"," " * 3,"quantity"," " * 3,"price")
        for data in zip(veg,quantity,price):
            print(f'{data[0]:<15}{data[1]:<10}{data[2]:<4}rupees')
        veg_cart = []
        qty_cart = []
        amt_cart = []
        bill = False
        while True:
            if bill == True:
                break
            else:
                while True:
                    ch = int(input("enter a number(1.add cart 2.update cart 3.remove cart 4.view cart 5.billing 6.exit):"))
                    
                    if ch == 1:
                        while True:
                            item = input("enter veg name(veg_name / done):")
                            if item == "done":
                                break
                            elif item in veg:
                                quant = float(input("enter how many kgs:"))
                                idx = veg.index(item)
                                if quant <= quantity[idx]:
                                    price1 = quant * price[idx]
                                    quantity[idx] = quantity[idx] - quant
                                    veg_cart.append(item)
                                    qty_cart.append(quant)
                                    amt_cart.append(price1)
                                    print("successfully added")
                                else:
                                    print(quantity[idx],"out of stock")
                            else:
                                print(item,"is not available")
                            
                    elif ch == 2:
                        while True:
                            op = int(input("enter a number(update(1.veg,2.quantity)3.done):"))
                            if op == 3:
                                break
                            
                            elif op == 1:
                                old_veg = input("enter a veg name to replace:")
                                if old_veg in veg_cart:
                                    idx1 = veg_cart.index(old_veg)
                                    new_veg = input("enter a new veg name:")
                                    if new_veg in veg:
                                        idx = veg.index(new_veg)
                                        quant = int(input("enter no of kgs:"))    
                                        if quant <= quantity[idx] :
                                            veg_cart[idx1] = new_veg
                                            qty_cart[idx1] = quant
                                            quantity[idx] = quantity[idx] - quant
                                            print("updated successfully")
                                        else:
                                            print(quantity[idx],"out of stock")
                                    else:
                                        print(new_veg,"not available")
                                else:
                                    print(old_veg,"not in veg_cart")
                                
                            else:
                                item = input("enter a veg name(veg_name / done):")
                                if item in veg:
                                    idx1 = veg.index(item)
                                    if item in veg_cart:                              
                                       idx = veg_cart.index(item)
                                       quant = int(input("enter no of kgs:"))
                                       if quant <= quantity[idx1]:
                                            qty_cart[idx] = quant
                                            quantity[idx1] = quantity[idx1] - quant
                                            print("sucessfully updated")
                                       else:
                                           print(quantity[idx1],"out of stock")
                                    else:
                                        print(item,"is not in veg_cart")
                                else:
                                    print(item,"is not in veg")
                                    
                    elif ch == 3:
                        while True:
                            item = input("enter a veg name(veg_name / done):")
                            if item == "done":
                                break
                            if item in veg_cart:
                                idx = veg_cart.index(item)
                                del veg_cart[idx]
                                del qty_cart[idx]
                                del amt_cart[idx]
                                print("sucessfully deleted")
                            else:
                                print(item,"not not found")
                                
                    elif ch == 4:
                                for cart in zip(veg_cart,qty_cart,amt_cart):
                                    print(f'item:{cart[0]:<10}quantity:{cart[1]:<5}price:{cart[2]:<5}rupees')
                                
                    elif ch == 5:
                        name = input("enter a name:")
                        ph_no = int(input("enter a number:"))
                        f_d = ph_no[0]
                        if (len(ph_no) >= 10 and len(ph_no) <= 12) and int(f_d) > 5:
                            user_name.append(name)
                            user_ph.append(ph_no)
                            
                            print("*"*10,"nitya's shop","*"*10)
                            print("user name:",name)
                            print("user ph.no:",ph_no)
                            for cart in zip(veg_cart,qty_cart,amt_cart):
                                print(f'{cart[0]:<10}{cart[1]:<5}{cart[2]:<5}rupees')
                            print("-" * 20)
                            print("-" * 5,"total =",sum(amt_cart))
                            bill = True
                            veg_cart.clear()
                            qty_cart.clear()
                            amt_cart.clear()
                        else:
                            print("enter valid phone number")
                    else:
                        break
            break
            
    

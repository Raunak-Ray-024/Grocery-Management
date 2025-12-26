from pathlib import Path
import json
import random
import string
class Grocery:
    database='database.json'
    data=[]
    try:
        if Path(database).exists():
            with open(database) as fs:
                data=json.loads(fs.read())
        else:
            print("we are facing some issues")
    except Exception as err:
        print("an error occured", err)

    @classmethod
    def __update(cls):
        with open(cls.database,'w') as fs:
            fs.write(json.dumps(cls.data))

    def product_details(self):
        d={
            "product_id":int(input("enter product id: ")),
            "product_name":input("enter product name: "),
            "price":int(input("enter price: ")),
            "quantity":int(input("enter unit: ")),
            "expiry":int(input("enter year: ")),
            "total_amount":0
        }
        Grocery.data.append(d)
        Grocery.__update()
    
    def upadte_product(self):
        product_id=int(input("enter product id: "))
        user_data=[i for i in Grocery.data if i['product_id']==product_id]
        if not user_data:
            print("invalid")
        else:
            price=int(input("enter updated price: "))
            quantity=int(input("enter updated quantity: "))
            expiry=int(input("enter upadted date: "))
            user_data[0]['price']=price
            user_data[0]['quantity']=quantity
            user_data[0]['expiry']=expiry
            Grocery.__update()
            print("updated")
    
    def view_details(self):
        product_id=int(input("enter product id: "))
        user_data=[i for i in Grocery.data if i['product_id']==product_id]
        if not user_data:
            print("invalid")
        else:
            for key, value in user_data[0].items():
                print(f"{key} : {value}")
            # for i in user_data[0]:
            #     print(f"{i}:{user_data[0][1]}")
            print("displayed")
    
    def delete_product(self):
        product_id=int(input("enter product id: "))
        user_data=[i for i in Grocery.data if i['product_id']==product_id]
        if not user_data:
            print("invalid")
        else:
            for i in Grocery.data:
                if i['product_id']==product_id:
                     Grocery.data.remove(i) 
            Grocery.__update()
            print("data deleted")
    
    def total_amount(self):
        product_id=int(input("enter product id: "))
        user_data=[i for i in Grocery.data if i['product_id']==product_id]
        if not user_data:
            print("invalid")
        else:
            price = user_data[0]["price"]
            quantity = user_data[0]["quantity"]
            total_amount=price*quantity
            user_data[0]['total_amount']=total_amount
            Grocery.__update()
            print(f"Total Amount = {total_amount}Rs.")
        print("Amount dispalyed")


        

user=Grocery()
print("press 1 to add product")
print("press 2 for updating details")
print("press 3 for viewing product")
print("press 4 for deleting product")
print("press 5 for total amount")

check=int(input("enter your choice: "))
if check==1:
    user.product_details()
if check==2:
    user.upadte_product()
if check==3:
    user.view_details()
if check==4:
    user.delete_product()
if check==5:
    user.total_amount()
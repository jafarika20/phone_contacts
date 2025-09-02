class phone_number:
    def __init__(self):
        self.data=[]
    def add(self):
        number=int(input("Enter your number pleas :"))
        name=input("Enter your name pleas :")
        self.data.append({"name":name,"number":number})
        print("added your number .")
    def search_number(self,name):
        for i in self.data:
            if i["name"]==name:
                print(f"{i['name']}  : {i['number']}")
                break
        else:
            print(f"can not fond number{name}.")
my_phone=phone_number()
my_phone.add()
my_phone.add()
my_phone.search_number("karo")
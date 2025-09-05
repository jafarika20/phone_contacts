class phone_contacts:
    def __init__(self):
        #محلی برای ذخیره کردن داده ها
        self.data=[]
    def add(self):
        while True:
            #برای احتمال ورودی غیر عددی در شماره تماس
            try:
                number=int(input("Enter your number pleas :"))
            except ValueError:
                not_number=input("you shoud use a number ....(range(0-->9) ):\n Do you went to try again ? (y/n)")
                if not_number == "y" or not_number =="Y" :
                    continue
                else:
                    #هنگامی که کاربر میلی به دادن شماره ندارد
                    number="None"
                    break
            #چک کردن درست بودن تعداد ارقام 
            if len(str(number))==10:
                break
            else:
                not_eleven=input("It must be eleven digits .\n Do you went to try again ? (y/n)")
                if not_eleven == "y" or not_eleven == "Y":
                    continue
                else:
                    #هنگامی که کاربر نیازی به تلاش مجدد نمیبیند 
                    number=" None "
                    break
        while True:
            #برسی این که ایا اسم تکراری است یا خیر
            temp=False
            name=input("Enter your name pleas :")
            for i in self.data:
                if i["name"]==name:
                    print("This name is duplicated .\n\t\ttry again :")
                    temp=True
                    break
            if temp==True:
                continue
            self.data.append({"name":name,"number":number})
            print("added your number .")
            break
    def search_number(self,name):
        for i in self.data:
            if i["name"]==name:
                print(f"{i['name']}  : {i['number']}")
                break
        else:
            print(f"can not fond number{name}.")
    def delete_number(self):
        user_input =input("Enter your name for delet in phone concats :")
        if self.data == []:
            print("There is nothing to delete .")
        else :
            for name in self.data:
                if name["name"]== user_input :
                    self.data.remove(name)
                    print("number deleted .")
                    break
            else:
                print(f"not found number of : {user_input}") 
my_phone =phone_contacts()
my_phone.add()
my_phone.add()
my_phone.search_number("karo")
my_phone.delete_number()
my_phone.delete_number()
my_phone.delete_number()
my_phone.delete_number()
print(my_phone.data)
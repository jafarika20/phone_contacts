class My_phone:
    def __init__(self):
        self.data=[]
    def add(self,number,name):
        self.data.append({"name":name,"number":number})
    def delete_number(self):
        user_input =input("Enter your name for delet in list :")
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

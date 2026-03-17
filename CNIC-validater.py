from datetime import datetime
import random
nadra_db = {}
while True:
    
    print("----- NADRA MANAGEMENT SYSTEM -----")
    print("1 Apply new ID card")
    print("2 View record")
    print("3 Update your information ")
    print("4 Exit")
    
    part1 = random.randint(10000,99999)
    part2 = random.randint(1000000,9999999)
    part3 = random.randint(1,9)
    genID = str(part1) + "-" + str(part2) + "-" + str(part3) 
    choice = input("What you want to do....")
    if(choice == "1"):
        print("Apply process start")
        user_name = input("Enter your name : ")
        father_name = input("Enter your father name : ")
        mother_name = input("Enter your mother name : ")
        cast = input("Enter your cast : ")
        address = input("Enter your address : ")
        exp = datetime.today().year + 10
        nadra_db[genID] = {
    "Name" : user_name,
    "FatherName" : father_name,
    "MotherName" : mother_name,
    "Cast" : cast,
    "Address" : address,
    "Expiry" : exp,
    "ID_number" : genID
}
        print("Your record is saved in Nadra data base..")
        print("You can see your record by using your cnic : ", genID )
    elif(choice == "2"):
        ID = input("Enter your ID card number :")
        if(ID in nadra_db):
            print(nadra_db[ID])
        else:
            print("No record found")
    elif(choice == "3"):
        ID = input("Enter your ID card number :")
        if(ID in nadra_db):
            print("User found..")
            updation =input("What do you want to update ? ")
            if(updation == "Address"):
               print("This is your current address", nadra_db[ID]["Address"])
               new_add = input("What will be your new address ?")
               nadra_db[ID]["Address"] = new_add
               print("New address updated")
            elif(updation == "Name"):
                print("This is your current name", nadra_db[ID]["Name"]) 
                new_name = input("What will be your new name ?")
                nadra_db[ID]["Name"] = new_name
                print("New name is update")
            elif(updation == "FatherName", nadra_db[ID]["FatherName"]): 
                new_Fname = input("What will be your new Father name ?")
                nadra_db[ID]["FatherName"] = new_Fname
                print("Father name is updated")
            elif(updation == "MotherName", nadra_db[ID]["MotherName"]): 
                new_Mname = input("What will be your new Mother name ?")
                nadra_db[ID]["MotherName"] = new_Mname
                print("Father name is updated")
            else:
                print("Invalid demand")
        else:
            print("No record found")
    elif(choice == "4"):
        print("Thanks for using this Nadra app")
        
    else:
        print("Invalid choice ")

    




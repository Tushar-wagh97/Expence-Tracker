# Expence Tracker Project

expencesList = [] #List Of Expence in Form Of dictionary
print("Welcom To Expence Tracker")

while True:
    print("=====Option's=====")
    print("1. Add Expence")
    print("2. View All Expence")
    print("3. View Total Money Spent")
    print("4. Exit")

    choice = int( input(" Please Enter Your Choice:"))

#Add Expence 
    if(choice==1):
        date=input("That Date You Spent Money: ")
        category=input("what kind of expenses were incurred: -Like(Food, Travel, medicine, Books)")
        description=input("If Any Detail: ")
        amount=float(input("Enter The Amount"))

        expence={
            "date": date,
            "category":category,
            "description":description,
            "amount":amount 
             }

        expencesList.append(expence)
        print("\n Done. Expence Is Added Succesfully")

#2 View All Expenc
    elif(choice== 2):
            if(len(expencesList)==0):
                 print("No Expences Added, Please Go And Spent Your Money")
            else:
                print("====This Is Your Expence====")
                count=1 
                for moneySpent in expencesList:
                    print(f"Money Spent {count} -> {moneySpent["date"]} , {moneySpent["category"]} , {moneySpent["description"]} , { moneySpent["amount"]}")
                    count=count+1

# 3. View Total Spending 
    elif(choice==3):
            total=0
            for moneySpent in expencesList:
                total =total+moneySpent["amount"]
            print("\n Money Spent= ",total)



#4. Exit
    elif(choice==4):
        print("Thank You For Using This App")
        break
    else:
        print("Invalid Choice. Try Again")


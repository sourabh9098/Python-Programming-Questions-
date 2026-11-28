date = int(input("Enter a date :- "))
month = int(input("Enter a month :- "))
year = int(input("Enter a year : - "))

d31 = [1 , 3 , 5 , 7 , 8 , 10  , 12]
d30 = [4, 6, 9, 11]

if year > 0:
    if month == 2:
        if (year%4 ==0 and year%100) or year%400 == 0:
            if 0 < date <= 29 :
                print("Not valid date ")
            else:
                print("Not valid date")
        else:
            if 0 < date <= 28:
                print("Valid date")
            else:
                print("Not valid date")

    elif month in d31 :
        if 0 < date<= 31:
            print("Valid date ")
        else:
            print("Not valid ")
   
    elif month in d30:
        if 0< date <= 31:
            print("Valid date ")
        else:
            print("Not valid date ")

    else:
        print("Not valid Month")

else:
    print("Not valid year ")
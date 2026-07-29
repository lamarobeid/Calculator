def get_num(massage):
    while True:
     try:
         num = float(input(massage))
         return num
     except ValueError:
          print("Invalid , please enter a number")

print("############# Calculator ##############")

while True:
   print(" Choose an operation ")
   print(" 1. Addition ")
   print(" 2. Subtraction")
   print(" 3. Multiplication ")
   print(" 4. Division")
   print(" 5. Exit")

   choice = input(" Enter your choice between 1-5: ")

   if not choice.isdigit():
    print("Invaild , please enter a number between 1-5")    
    continue

   choice =int(choice)

   if choice < 1 or choice > 5:
    print("Invalid option, enter a number from 1-5")     
    continue 

   if choice == 1:
    first_num = get_num("enter the first number: ")
    second_num = get_num("enter the second number:")

    result = first_num + second_num
    print("The Result =" , result)

   elif choice == 2:
    first_num = get_num("enter the first number: ")
    second_num = get_num("enter the second number: ")

    result = first_num - second_num
    print("The Result =" , result)

   elif choice == 3:
    first_num = get_num("enter the first number: ")
    second_num = get_num("enter the second number: ")

    result = first_num * second_num
    print("The Result =" , result)

   elif choice == 4:
    first_num = get_num("enter the first number: ")
    second_num = get_num("enter the second number: ")

    if second_num == 0:
     print("can not divide by 0")
    else:
     result = first_num / second_num
     print("The Result =" , result)
   
   elif choice == 5:
    confirm = input("Are you sure you want to exit? (y/n):").lower()

    if confirm =="y":
     print("Exiting the calculator")
     break
    else :
     print(" staying in ")
# Calculator Project

Task = []
while True:
      print("/ ==== Calculator project ==== /")
      print("1. Addition")
      print("2. Subtraction")
      print("3. Multiplication")
      print("4. Division")
      print("5. Exit")

      choice = input("Enter your choice(1-5): ")

     # Addition
      if choice == '1':
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))
            result = num1 + num2
            print("The result of addition is: ", result)
        
      # Substraction
      elif choice == '2':
           num1 = float(input("Enter first number: "))
           num2 = float(input("Enter second number: "))
           result = num1 - num2
           print("The result of subtraction is: ", result) 

      # Multiplication 
      elif choice == '3':
           num1 = float(input("Enter first number: "))
           num2 = float(input("Enter second number: "))
           result = num1 * num2
           print("The result of multiplication is: ", result)

      # Division 
      elif choice == '4':
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))
            result = num1 / num2
            print("The result of division is: ", result)

      # Exit 
      elif choice == '5':
            print("Exiting the calculator. Goodbye!")
            break
      else:
            print("Invalid input. Please enter a number between 1 and 5.")
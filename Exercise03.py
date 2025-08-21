balance = 1000

transaction = input("Select the transaction you want to do (d, w, c or e to exit):")
while transaction != 'exit':

      if transaction == 'd' or transaction == 'D':
         amount = float(input("Enter the amount you want to deposit: "))
         balance = balance + amount
         print("Your balance is:", balance)

      elif transaction == 'w' or transaction == 'W':
           amount = float(input("Enter the amount you want to withdrawal: "))
           balance = balance - amount
           print("Your balance is:", balance)

      elif transaction == 'c' or transaction == 'C' :
           print("Your balance is:", balance)

      else:
          print("Invalid transaction")
      transaction = input("Select the transaction you want to do (d, w, c or e to exit) :")
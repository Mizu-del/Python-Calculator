
while True:
    try:
        #Input from User

        a = int (input("Enter 1st number: "))
        b = int(input("Enter 2nd number: "))

       #Initiation

        o = input('Enter the required operation: \n1. Addition \n2. Subtraction \n3. Multiplication \n4. Division \n5. Modulus \n6. Exponentiation \n7. Floor Division \n8. Exit \n')

        #Conditional Statements

        if o== '1':
            print('The sum of {} and {} is: {}'.format(a,b,a+b))
        elif o=='2':
            print('The difference of {} and {} is: {}'.format(a,b,a-b))
        elif o=='3':
            print('The product of {} and {} is: {}'.format(a,b,a*b))
        elif o=='4':
            print('The quotient of {} and {} is: {}'.format(a,b,a/b))
        elif  o=='5':
            print('The remainder of {} and {} is: {}'.format(a,b,a%b))
        elif o=='6':
            print('The result of {} raised to the power of {} is: {}'.format(a,b,a**b))
        elif o=='7':
            print('The floor division of {} and {} is: {}'.format(a,b,a//b))
        elif o==8:
            break
            print('Thank you for using the calculator, have a nice day!')
        else:
            print('Invalid Input')
    #Exception Handling
    
    except Exception:
        print('Error occured. Please check your value and try again.')
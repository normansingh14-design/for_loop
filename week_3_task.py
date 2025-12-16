#1. Take a number and print “Even” or “Odd”.
"""number=int(input('Enter a number:'))
if number==0:
    print(f'{number} is zero')
elif number%2==0:
    print(f'{number} is even')
else:
    print(f'{number} is odd')"""

#2. Take a character and print “Vowel” or “Consonant”. 
"""char=input('Enter a character:')
if char in "aeiou":
    print(f'{char} is vowel')
else
    print(f'{char} is constant')"""

 #3. Take age and print “Minor” if <18, else “Adult”. 
"""age=int(input("Enter the age:"))
if age<18:
    print('Minor')
else:
    print('Adult')"""

#4. Take marks (0–100) and print “Pass” if ≥40, else “Fail”.
"""marks=int(input('Enter marks:'))
if marks>=0 and marks<=100:
    if marks>=40:
        print('pass')
    else:
        print('fail')
else:
    print('Invalid mark')"""

#5. Take 3 numbers and print the largest using only if-else  
"""num1=int(input('Enter the first number:'))
num2=int(input('Enter the second number:'))
num3=int(input('Enter the third number:'))
if num1>num2 and num1>num3:
    print(f"{num1} is gratest")
elif num2>num1 and num2>num3:
    print(f'{num2} is greatest')
else:
    print(f'{num3} is greatest')"""

#6. Take a month number (1–12) and print the month name.  
"""month_number=int(input('Enter the month number:'))
if month_number>0 and month_number<=12:
    if month_number==1:
        print('january')
    elif month_number==2:
        print('febuary')
    elif month_number==3:
        print('march')
    elif month_number==4:
        print('april')
    elif month_number==5:
        print('may')
    elif month_number==6:
        print('june')
    elif month_number==7:
        print('july')
    elif month_number==8:
        print('august')
    elif month_number==9:
        print('september')
    elif month_number==10:
        print('october')
    elif month_number==11:
        print('november')
    elif month_number==12:
        print('december')
else:
    print('Invalid number')"""

#7. Take temperature in Celsius → print “Hot” (>35), “Warm” (25–35), “Cold” (<25)
"""temp=int(input('Enter temperature in celsius:'))
if temp>35:
    print('Hot')
elif temp>=25 and temp<=35:
    print('Warm')
else:
    temp<25
    print('cold')"""

#8. Take salary → if >50000 print “High”, elif >30000 print “Medium”, else “Low”.  
"""sal=int(input('Enter the salery amount:'))
if sal>50000:
    print('High')
elif sal>30000 and sal<=50000:
    print('Medium')
else:
    print('Low')"""

#9. Take a number → print “Positive”, “Negative”, or “Zero”
"""num=int(input("Enter a number:"))
if num>0:
    print(f'{num} is positive')
elif num<0:
    print(f'{num} is negative')
else:
    print(f'{num} is zero')"""

#10. Take day number (1–7) → print “Weekday” or “Weekend”. 
"""day=int(input('Enter a day number:'))
if day>0 and day<=7:
    if day==7:
        print("weekend")
    else:
        print('weekday')
else:
    print('invalid number')"""

  #11. Take a number → check if it is divisible by both 5 and 7. 
"""num=int(input('Enter a number:'))
if num%5==0 and num%7==0:
    print(f'{num} is divisible by 5 and 7')
else:
    print(f'{num} is not divisible by 5 and 7')"""

# Write a program to check weather the number is between 1 and 100.
"""num=int(input("Enter a number:"))
if num>1 and num<100:
    print('The number is between 1 and 100')
else:
    print('The number is not ion between 1 and 100')"""

#qno 3
"""n= int (input("enter a number: "))
if n % 2 ==0:
   print("even")
else:
    print("odd")"""


# qno4
"""marks= int (input("enter the marks :"))
if 90 <=marks <= 100:
   print("A+")
elif 80<= marks<=89:
    print("A")
elif 70<= marks <= 79 :
  print("B+")
elif 60<= marks <= 69 :
  print("B")
elif 50<= marks <= 59:
  print("C")
elif 0<= marks <40:
  print =("E")
else:
  print ("invalid marks")"""
    
    # qno 5

"""num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))
op = input("Enter operator (+, -, *, /): ")
if op == "+":
   print("Result =", num1 + num2)
elif op == "-":
   print("Result =", num1 - num2)
elif op == "*":
   print("Result =", num1 * num2)
elif op == "/":
   print("Result =", num1 / num2)
else:
  print("Invalid operator")"""

#qno:6
"""age = int(input("Enter your age: "))
if age >= 18:
   print("Eligible for voting")
else:
   print("Not eligible for voting")"""

# qno 8
"""username = input("Enter username: ")
password = input("Enter password: ")
correct_username = "admin"
correct_password = "1234"
if username == correct_username:
    if password == correct_password:
      print("Login successful")
    else:
      print("Wrong password")
else:
   print("Wrong username")"""


#qno9
"""num = int(input("Enter a number: "))
if num % 5 == 0:
   print("Number is divisible by 5")
else:
  print("Number is not divisible by 5")"""

# qno 10
"""a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))
if a == b and b == c:
   print("All numbers are equal")
elif a == b or b == c or a == c:
  print("Two numbers are equal")
else:
  print("All numbers are different")"""

#Qno 11
"""p1 = input("Player 1 (rock/paper/scissors): ")
p2 = input("Player 2 (rock/paper/scissors): ")
if p1 == p2:
  print("It's a tie!")
else:
    if p1 == "rock":
        if p2 == "scissors":
         print("Player 1 wins!")
        else:
           print("Player 2 wins!")
    elif p1 == "paper":
        if p2 == "rock":
           print("Player 1 wins!")
        else:
          print("Player 2 wins!")
    elif p1 == "scissors":
        if p2 == "paper":
           print("Player 1 wins!")
        else:
           print("Player 2 wins!")
    else:
      print("Invalid move")"""

#qno 12
"""current_floor = 5
pressed_floor = int(input("Enter floor number: "))

if pressed_floor > current_floor:
   print("Lift will go up")
elif pressed_floor < current_floor:
   print("Lift will go down")
else:
  print("Lift will stay")"""

"""
student_records={'ram':9876,'shyam':9856}
student_records.update({'hari':7656})
print(student_records)"""

student_records={'ram':9876,'shyam':9856}
student_records=dict(sorted(student_records.item))
new_key='Ram'
old_key='ram'
student_records[new_key]=student_records.pop(old_key)
print(student_records)
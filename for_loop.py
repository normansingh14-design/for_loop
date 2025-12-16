#1. Write a Python script using a for loop and the range() function to iterate through the numbers from 1 up to and including 5.
#Inside the loop, check if each number is even or odd, and then print the result in the format: "Number X is [even/odd]."

"""for i in range(1,6):
    if i%2==0:
        print(f"Number {i} is even")
    else:
        print(f"Number {i} is odd")"""

#2. Write a Python script that uses a for loop to calculate the sum of all elements in the given list.
#list = [10,20,30,40]
#Your script must:
#Initialize a variable to keep track of the running total.
#Iterate through the data list using a for loop.
#Inside the loop, print the value currently being added and the new running total.
#Finally, print the total sum after the loop finishes.
#Added 10. Running total is 10.
#Added 20. Running total is 30.
#Added 30. Running total is 60.
#Added 40. Running total is 100.
#------------------------------
#Total Sum: 100

"""list=[10,20,30,40]
Running_total=0
for i in list:
    Running_total+=i
    print(f'Added {i}.Running total is',Running_total)
print("--------------------------")
print('Total sum:',Running_total)"""

#3. Write a program that uses a for loop to iterate through the list student_names = ["Ram", "Hari", "Sita"]
#and prints a personalized message for each student in the format 'Hi [Name], your course approval is ready!'.
#Include the header ' --- Email Greetings Generated ---' before the loop.

"""print("---Email Gretting Granted---".upper())
student_name=['Ram','Hari','Sita']
for i in student_name:
    print(f'Hi {i}, your course approval is ready!')"""

#4. write a program that iterates through the list of chapter page counts [45, 30, 50, 40] 
#and (starting the count at 1) to print a message for each chapter in the format: 'Chapter [Number] has [Pages] pages.'.
#Include the header '--- Book Chapter Summary ---'."

"""print("---book chapter summary".upper())
page_count=[45,30,50,40]
chapter=0
for i in page_count:
    chapter+=1
    print(f'Chapter {chapter} has {i} pages')"""

#5. Write a Python script to calculate the product (multiplication) of all numeric elements 
#in a given list. given list=[4,5,3,2]

"""list=[4,5,3,2]
product=1
for i in list:
    product=product*i
print(product)"""

#6. multiplication table of a given number. number= 11

"""num=11
for i in range(1,11):
    table=num*i
    print(f'{num}*{i}={table}')"""

#7. reverse a list given list = [3,2,1,4,5]

"""list=[3,2,1,4,5]
list2=[]
for i in list[5::-1]:
    list2.append(i)
print(list2)"""

#8.  You have two lists of numbers, and you need to find out which numbers appear in both lists. 

"""list=[1,2,3,4,5]
list2=[3,4,5,6,7]
common=[]
for i in list:
    if i in list2:
        common.append(i)
print(common)"""

#9. Given list is lst=[1,2,3,4] but print 1 and 4 only

"""list=[1,2,3,4]
choosen=[]
for i in list[0:4:3]:
    choosen.append(i)
print(choosen)"""

#10. Given list is lst=[1,2,3,4] but print 1 2 and 4 only 

"""list=[1,2,3,4]
list2=[1,2,4]
common=[]
for i in list:
    if i in list2:
     common.append(i)
print(common)"""
""
"""list=[1,2,3,4]
list.remove(3)
print(list)"""

#11. Given list is [1,2,3,4] but expected output is [1,"a",2,4]

"""list=[1,2,3,4,]
for i in list:
    if i==3:
        list.remove(i)    
list.insert(1,'a')
print(list)"""

#12. Given list is [1,2,3,4,5] separate the elements into odd and even categories.
"""
list=[1,2,3,4,5]
odd=[]
even=[]
for i in list:
    if i%2==0:
        even.append(i)
    else:
        odd.append(i)
print(even)
print(odd)"""

#13. Write a program to determine whether a given number is a prime number.

num=int(input('Enter a number:'))
count=0
for i in range(1,num+1):
    if num%i==0:
        count+=1
if count==2:
     print(f'The number is prime number')
else:
     print(f'The number is not prime number')
      




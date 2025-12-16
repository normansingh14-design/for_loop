#print('*'*28)
#ticket_no=12007
#movie='inception'.title()
#seat='f-12'
#show_time='07:30 pm'
#print('MOVIE TICKET'.center(30))
#print(('Ticket:TKT-' + str(ticket_no)).center(27))
#print(('Movie:' + movie).center(27))
#print(('Seat:' + seat).center(21))
#print(('Time:'+ show_time).center(25))

#print('*'*28)
#programming='python programming'
#print(programming[C:7])
#age=35
#print(type(str(age)))
#name='keshab'
#if len(name)>=8
# write a program that asks the user for their full name and then prints a clean,formated username.
#username=input('Enter your full name').lower()
#step1=username.split()
#print('_'.join(step1))
#username=input('Enter your secret password').lower()
#step1=username.maketrans('aeios','@3!0$')
#print(f'your agent code is:{username.translate(step1)}0##9')
#word='i love south indian movies'
#step1=(word.split())
#print(' '.join(step1[::-1]))

#name=input('enter your name').lower()
#print(name).title()

#phone_number=input('Enter your phone number')
#step1=phone_number.relace('-',' ').replace

#images='image1.jpg'
#print(images.endswith(('.jpg','.png')))


"""email=input('enter your email')
username=email.strip().split('@')[0].replace('.','')
print(f'your username:{username}')"""

"""name='love'
print(name.isupper())"""

"""password='abc@123'
flag=False
#print(password.isupper())
for i in password:
    if i.isupper():
        flag=True
        break
    print(flag)"""

"""import string
string=string.punctuation
print(string)"""

"""password='abc'
print ('a' in password)"""
"""
name=input('enter your name')
print(name)"""

"""num1=input('enter a first number:')
num2=input('enter a second number:')
print(num1+num2)"""

"""num1=eval(input('enter a first number:'))
num2=eval(input('enter a second number:'))
print(num1+num2)
"""
#integer=10 12 23 243
#float=12.23
#boolean true false
#complex number 2+3j
"""a=2+3j
print(a.real,a.imag)"""

#list[]
"""tuple=(1,2,3,4)
print(type(tuple))"""

#{1,2,3} set
#dictionary{key:value}
"""student_grade={'ram':'A+','shyam':'A+'}
a={}
print(type(a))"""

#empty set set()
"""a=set()
print(type(a))
a={*()}
print(type(a))"""


"""username=input("enter a slogan") .strip().title()
print('*'*50)
print(username.center(50))
print('*'*50)"""

"""password=input('enter your password')
step1=len(password)-2
step2=password[0]+ '*'*step1+password[-1]
print(step2)
"""

"""
convert=input('enter your message')
print('*'*30)
step1=convert.center(30)
step2=step1.replace('a','✈️').replace('e','🐘')

print(step2)"""

"""number=input('enter your number:')
print('*'*30)
step1=number[:4]

step2=number[-4:]
step3=6*'*'
print(''.join((step1,step3,step2)))
print('*'*30)"""
"""
domin=input('enter your url')
print('*'*30)
step1=domin.rstrip().split('.')[0]
print(step1)"""

"""num1=11
num2=13
print(num1/num2)"""

"""student_name=['ram','laxman','hari']
name=input('enter a student name:')
if name in student_name:
    print(f'{name} is present')
else:
    print(f'{name} is not available')

    if name not in student_name:
        print('true')
    else:
        print('false')"""

"""num1=13
print(~num1)"""

# if given value is positive
# convert into binary and asign sign bit
#1's complement
#2's complement

# if given value is negative
# convert into binary and asign sign bit
#1's complement
#2's complement
# truth table
"""
year='2025'
month='11'
day='23'
print(year,month,day,sep='/')
for i in range(5):
    print(i,end=' ')"""

"""items=[3,5,7,9,11,13]
item=items.pop(4)
item=insert()"""
"""
student_list={'id1':{'name':'ram','gender':'male','age':12}}
print(student_list['id1']['gender'])"""

"""first_set={23,42,65,57,78,83,29}
second_set={57,83,29,67,73,43,48}"""

"""sample_list=[87,45,41,65,94,41,99,94]
step1=set(sample_list)
step2=tuple(step1)
print(F'max no:{max(step2)}')
print(F'min no:{min(step2)}')"""


"""i,j,k=10,1,11


if i< 10:
    if j>5:
        print("result:A")
    else:
        if k%2==0:
            print("result B")
        else:
            print("result :C")

else:
    if k> 10:
        if i==k :
            print("resutl D")
        else: 
            print("result E")

    else:
        print("result F")"""

#a=result A
#b=result C
#c=result B
#d=result D
#e=result F
#f=result E


"""num=int(input('Enter a number:'))
if num>=0:
    if num%2==0:
        print('The number is even')
    else:
        print('The number is odd')
else:
    print("its negative number")"""

"""a=5
b=6
temp=a
a=b
b=temp
print(a)
print(b)"""

"""items=[1,2,3,4]
for i in items:
    print(i)"""

"""items=[1,2,3,5]
for i in range(len(items)):
    print(i," ",items[i])"""

"""num=int(input('enter a number:'))
for i in range(1,11):
    print(num,"*",i,"=",num*i)"""

"""num=int(input('enter a number:'))
for i in range(10,0,-1):
    print(num,"*",i,"=",num*i)"""
"""
items=[1,2,3,4,5,6,7,8,9,10]
#num=int(input('enter a number:'))
for i in items:
   if i%2==0:
    print(f'{i} is even')"""

"""items=[1,2,3,4,5,6,7,8,9,10]
even_number=[]
for i in items:
   if i%2==0:
    even_number.append(i)
print(even_number)"""

"""str="python programming"
vowel=[]
const=[]
for i in str:
    if i in ("a","e","i","o","u"):
        vowel.append(i)
    else:
        const.append(i)
print(vowel)
print(const)"""


"""list=[1,2,3,4]
total=0
for i in list:
    total += i
print('sum of the list',total)"""

"""list=[1,3,4,"a",5,11,-11,12,-13]
total=0
for i in list:
    if isinstance(i,int):
      if i>0:
       if i%2==0:
            total+=i
print(f'The sun of even integer is',total)"""

list=[2,3,4,1,8,9]
list2=[]
for i in list[5::-1]:
  list2.append(i)
print(list2)



        
    
    

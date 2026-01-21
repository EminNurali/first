# name = "Alice"
# age = "40"
# city = "Bishkek"
# message = "Привет. Меня зовут " + name + ". Мне " + age + " лет. " + "Я живу в " + city
#
# print(message)
#
# a=5
# b=10
# c=a
# a=b
# b=c
# print(a)
# print(b)
#
# x = 10
# print(type(x))
# x = 3.14
# print(type(x))
# x = "PI"
# print(type(x))13
# x = True
# print(type(x))
#
# name = "Munara"
# number = "11"
# boolean = True
# pi = 3.14
# message = f'Привет. Меня зовут {name}. Мое любимое число {pi}. Значение булеана {boolean}'
# print(message)
#
# a=10
# b=3
# print(a+b)
# print(a-b)
# print(a*b)
# print(a/b)
# print(a//b)
# print(a%b)
#
# r = 5
# pi = 3.14
# area = pi * r * r  #pi*r**2
# area2 = int(area)
# print(area2)
#
# celc = 4
# far = (celc * (9//5)) + 32
# print(far)
#
# b=10
# print(f'Ваш билет стоит, {b}  $.')
#
# vozrast = int(input("Введите возраст "))
# bilet = 0
# if(5 <= vozrast <=18):
#     bilet = 2
# elif(18 < vozrast <=60):
#     bilet = 5
# elif(vozrast >60):
#     bilet = 3
# else:
#     bilet =0
#
# print("Ваш билет стоит ", bilet, "$.\n")
#
# str = input("Введите membership уровень и сумму товаров ")
# membership, summa = str.split()
# summa = float(summa)
# if(membership == "Gold"):
#     summa = summa*0.8
#     #summa = summa - summa*0.2
# elif(membership == "Silver"):
#     summa = summa*0.9
# elif(membership == "Bronze"):
#     summa *=0.95
# else:
#     print("Sorry. No discount for you")
#
# print("Summa so skidkoy=",summa, '\n')
#
#
# d = {"emil":50, "eleonora":18, "iskender":17}
# str = input("Введите имя для поиска ")
#
# def find(d,str):
#     if(str in d):
#         return d[str]
#     else:
#         print("Netu takogo usera")
#
# print(find(d,str))
# str = input("Введите нового юзера и возраст ")
# user, vozrast = str.split(" ")
#
# def addUser(d,user, vozrast):
#     if(user in d):
#         print("User exists")
#     else:
#         d[user]=vozrast
#         print("User added")
#
# addUser(d,user,vozrast)
# print(d)
#
# def changeUser(d, user, vozrast):
#     if(user in d):
#         d[user] = vozrast
#
# str = input("Введите юзера, возраст и функцию")
# user, vozrast, task = str.split(", ")
#
# user, vozrast, task = input("Введите юзера, возраст и функцию ").split(",")
# if(task == "add"):
#     addUser(d, user, vozrast)
# elif(task == "change"):
#     changeUser(d, user, vozrast)
# else:
#     print("Task not found")
#
# print(d)
#
#
# def sum(lst):
#     summa = 0
#     for i in lst:
#         summa=summa+i
#     return summa
# array = [1,2,3,4,5,6,7,8,9,10]
# print(sum(array))
# import array
#
#
#
#
#
# array = [1,2,3,4,5,6,7,8,9,10]
# def countEvenNumbers(lst):
#     counter=0
#     for i in lst:
#         if(1%2==0):
#             counter +=1
#     return counter
# print(countEvenNumbers(array))
#
#
#
#
# array = [16,15,105,1530]
#
# def sumOFDigits(lst):
#     for i in lst:
#         strELement = str(i)
#         #'privet' = ['p','t','y','r','q','h']
#         #54
#         summa=0
#         for j in strELement:
#             intELement = int(j)
#             summaa = summa+intELement
#         sumArray.append(summa)
#     return sumArray
#
# print(sumsumOFDigits(array))
#
#try:
#    x=int(input())
#    if x >0 or x==0:
#        x +=5
#        print(x)
#    else:
#        while x < 0:
#            x = 5
#            print(x)
#        print(x)
#except ValueError:
#    print("нужно вести число")

try:
    x=int(input())
    if x >0:
        x = (x+5)**2-1
        print(x)
    else:
        while x < 0:
            x += 5
            x=(x+5)**2
                
        print(x)
except ValueError:
    print("нужно вести число")
print("Превратите слово ПТИЦА в слово ПИЦЦА за 5 итераций(повторений). Вводить нужно символы из слова ПТИЦА")

word = "Птица"
word2 = word[0]+word[2]+word[3]+word[3]+word[4]

print("Пожалуйста введите индекс номера: например 0 соответствует букве *П* в слове ПТИЦА")
answer = (word[int(input())]+word[int(input())]
          +word[int(input())]+word[int(input())]+word[int(input())])
if answer==word2:
    print("Правильно! : " + answer)
else:
    print("Не правильно! : " + answer)


# task
# what going to be outputted in both cases? are results going to bee the same?
variable_1 = 3
print(variable_1 * 4)
# and what going to be outputted here?
variable_2 = '3'
print(variable_2 * 4)#3333
# task
# What is happening in this app?
a = input('Введите число: ')
a = int(a)
a *= 10# a *= 10
print(a)
'''
this is the multi-line string literal
and you can achieve this by using triple quotes
'''
"""
or by using triple
double-quotes. this is similar to multi-line
comments in C# /* */.
"""
# what's wrong with this app?
"""
x = 'три'
x = int(x)
print(x)
"""
# do this task by yourself
num1 = 10
num2 = 18
sumOfNums = num1 + num2
print(sumOfNums)
# task
"""
У Коли, Саши, Маши и Арсения в сумме 179 рублей. Известно, что
у Саши 39 рублей, у Маши 43, у Арсения 49. Выведите на экран
сумму денег Коли и Арсения.
"""
# solution
money_Sasha = 39
money_Masha = 43
money_Arseniy = 49
money_OfAllTogether = 179
money_Kolia = money_OfAllTogether - (money_Sasha + money_Masha + money_Arseniy)#то что в скобках это приоритет
sumOfMoney_KoliaArseniy = money_Kolia + money_Arseniy
print("The sum of Kolia and Arseniy money: " + str(sumOfMoney_KoliaArseniy))
# print("The sum of Kolia and Arseniy money: ", sumOfMoney_KoliaArseniy)
#============================================================================ ОСТАНОВИЛИСЬ ЗДЕСЬ
#task
'''
У Павла было 970 рублей. Сначала он купил новые шнурки за 237
рублей. Потом он заработал 134 рубля. После купил себя кубик
рубик за 543 рубля. Выведите сколько денег осталось у Павла.
'''
pavel_rub = 970
costOf_shurki = 237
earned_rub = 134
costOf_kubikRubik = 543
restOf_rub = pavel_rub - costOf_shurki + earned_rub - costOf_kubikRubik
print('rest of rubles : ' + str(restOf_rub)) #324
#task
'''
Напишите программу, которая сначала просит ввести первое
число, потом просит ввести вас второе число, после чего выводит
сумму этих двух чисел
'''
num1 = int(input('Пожалуйста введите первое число: '))
num2 = int(input('Пожалуйста введите второе число: '))
result = num1 + num2
print('Результат сложения двух чисел: ' + str(result))
#task
'''
Напишите программу, которая на просит ввести сначала первое
слово, потом второе, после чего выводит их в обратной
последовательности (например, первое введенное слово
‘молоко’, второе введенное слово ‘вкусное’. На выходе
программа должна напечатать ‘вкусное молоко’ )
'''
word1 = input('Введите первое слово: ')
word2 = input('Введите второе слово: ')
print(word2 + ' ' + word1)
#task
'''
Есть математическое выражение: (a + b)/75. a и b это
переменные, которые вводит пользователь с клавиатуры.
Выведите результат математического выражения с введенными
данными. Т.е. программа просит ввести a, потом просит ввести b,
после чего выводит результат выражения (a+b)/75.
'''
a = int(input('Введите первое число: '))
b = int(input('Введите второе число: '))
sumOfAB = (a + b) / 75
print('Результат вычисления (a + b)/75 : ' + str(sumOfAB))

a = int(input("Please enter first number, example: 351 "))
b = int(input("Please enter second number, example: 351 "))
print(f"The result of (a + b) / 75 expression is : {(a + b) / 75}")

name = input("Please enter your name, example Maxat : ")
lastName = input("Please enter your surname, example Idirisov : ")
print(f"Hello {name} {lastName}!")

#task
'''
Напишите программу, которая сначала просит ввести вас ваше
имя, потом вашу фамилию, а после выводит сообщение: “Привет,
<Ваше имя и фамилия, которые вы ввели>”.
'''
name = input('Введите ваше имя : ')
lastName = input('Введите вашу фамилию : ')
print('Привет ' + name + ' ' + lastName)
#task
'''
У Коли, Саши, Маши и Арсения в сумме 154 рубля. Известно, что у
Саши 39 рублей и 46 копеек, у Маши 43 рубля и 7 копеек, у
Арсения 49 рубля и 3 копейки. Найдите сколько денег у Коли.
(Вспомните про числа с точкой!)
'''
sumOfAllMoney = 154
money_sasha = 39.46
money_masha = 43.7
money_arseniy = 49.3
money_kolia = sumOfAllMoney - money_sasha - money_masha - money_arseniy
print('Деньги Коли : ' + str(money_kolia))
#print('Деньги Коли : ', money_kolia)
#task
'''
Напишите программу, которая просит ввести вас число, после
чего выводит три числа:1.Введенное число, умноженное на 52.
Введенное число, разделенное на 53. Число, на 26 больше
введенного. 
'''
usersInput = int(input('Введите число : '))
print('число * 52 = ' + str(usersInput * 52))
print('число / 53 = ' + str(usersInput / 53))
print('число + 26 = ' + str(usersInput + 26))
#===================================================ОСТАНОВИЛИСЬ ЗДЕСЬ
#task
'''
Напишите программу, которая просит вас ввести слово, потом
просит вас ввести число. Введенное число показывает, сколько
раз компьютер должен вывести слово.
'''

wordToPrint = input('Пожалуйста введите слово которое будет' 
                    + ' выведено в консоль определенное вами количество раз: ')
printIteration = int(input('Пожалуйста введите число, сколько '
                           +'раз нужно вывести в консоль ранее введенный текст: '))
for i in range(printIteration):
    print(wordToPrint, end="")
#you can achieve the same result without using for loop by this code
#print(wordToPrint * printIteration)
#task
'''
Напишите программу, которая преобразует введенное число с
плавающей точкой в целое
'''
print('Эта программа, преобразует введенное число с плавающей точкой в целое')
floatValue = float(input('Пожалуйста введите дробное число: '))
print('Число ' + str(floatValue) + ' после преобразования в целое число: ' + str(int(floatValue)))
#task
'''
Напишите программу для контроля прошедших через пост
охраны людей. Программа должна попросить пользователя
ввести число людей, прошедших пост за понедельник, вторник и
среду. После чего программа должна вывести сколько всего
людей прошло через пост охраны.
'''
mondayVisitors = int(input('Сколько человек прошли через пост в понедельник: '))
tuesdayVisitors = int(input('Сколько человек прошли через пост во вторник: '))
wednesdayVisitors = int(input('Сколько человек прошли через пост в среду: '))
allVisitors = mondayVisitors + tuesdayVisitors + wednesdayVisitors
print('Всего посетителей : ', allVisitors)
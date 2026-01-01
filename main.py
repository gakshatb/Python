class human:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def __str__(self):
        return f'{self.name} is {self.age} years'


class student(human):
    college = "WCE"

    def __init__(self, name, age, prn):
        super().__init__(name, age)
        self.prn = prn
        self.branch = self.branch()

    def __len__(self):
        return self.prn

    def __call__(self, *args, **kwargs):
        print(sum(args))
        return 'DONE'

    def branch(self):
        x = self.prn % 1000000
        x = x // 1000
        if x == 410:
            return 'Electronics'
        elif x == 510:
            return 'Computer Science'

    @classmethod
    def changecollege(cls):
        new_college = input('Enter new college: ')
        cls.college = new_college

    def __str__(self):
        # return super().__str__()
        return f'Student Name: {self.name}\nAge: {self.age}\nPRN: {self.prn}\nBranch: {self.branch}\nCollege: {self.college}'


class Triangle():
    def __init__(self, a, b, c):
        a, b, c = min(a, b, c), a + b + c - min(a, b, c) - max(a, b, c), max(a, b, c)
        self.a = a
        self.b = b
        self.c = c

    def Is_valid(self):
        if self.a + self.b <= self.c:
            return 'Invalid'
        if self.c + self.b <= self.a:
            return 'Invalid'
        if self.a + self.c <= self.b:
            return 'Invalid'
        return 'Valid'

    def Side_Classification(self):
        if self.Is_valid() == 'Valid':
            if self.a == self.b == self.c:
                return 'Equilateral'
            if self.a == self.b or self.a == self.c or self.c == self.b:
                return 'Isosceles'
            return 'Scalene'
        return "Invalid"

    def Angle_Classification(self):
        if self.Is_valid() == 'Valid':
            if self.a ** 2 + self.b ** 2 == self.c ** 2:
                return 'Right'
            if self.a ** 2 + self.b ** 2 > self.c ** 2:
                return 'Acute'
            if self.a ** 2 + self.b ** 2 < self.c ** 2:
                return 'Obtuse'
        return "Invalid"

    def Area(self):
        if self.Is_valid() == 'Valid':
            s = (self.a + self.b + self.c) / 2
            area = (s * (s - self.a) * (s - self.b) * (s - self.c)) ** 0.5
            return area
        return "Invalid"


a = student('Akshat', 20, 22410063)
g = student('Gayatri', 20, 22410052)
r = student('Rituka', 18, 22410029)
print("_________________________")
print(g)
# r.changecollege()
print("_________________________")
print(g)
print("_________________________")
print(r)
print(r(50, 54, 87, 0))
print(len(g))


# l = [1, 3, '27', '73', 52, '63', 30, 31, 4, '6', 9, '25', 3]
# for i in l:
#     if str(i).isnumeric() and int(i) > 6:
#         print(i)
# dt = dict(l)
# print(dt)
# for i, j, k, a in l:
#    print(i, j, k, a)
# x = 0
# while x < 100:
#     print(x)
#     x = x+1
# num = 6352
# gus = 5
# for i in range(1,gus+1):
#     e_num = int(input("Enter Your Number Here: "))
#     if e_num == num:
#         print(f'Congrats! You Guss The Correct Number')
#         break
#     elif e_num < num:
#         print('Your Entered Number Is Less Than The Actual Number')
#         print(f'You Left Have With {gus-i} Attempt')
#     else:
#         print('Your Entered Number Is Greater Than The Actual Number')
#         print(f'You Left Have With {gus - i} Attempt')
# print("!GAME OVER!")
# count = 0
# while(True):
#     if count%3==0:
#         print(count, end="")
#     if(count>15):
#         break
#     count += 1
# x = "abcdef"
# for i in x:
#     print(i, end="")
# print(2**3+(5+6)**(1+1))
# print(type(5/2))
# print(type(5//2))
# x = 'abcd'
# for i in x:
#     print(i.upper())
# print("ab"+"c")
# i = 0
# while i < 3:
#     print(i)
#     i += 1
#     if i == 3:
#         break
# else:
#     print(0)
# import datetime
# from calendar import month
# print(month(theyear=2023, themonth=10))
# set1 = {1,2,5,3,4,5,6,7,543,2,4,5}
# print(set1)
# set2 = {1,2,53,4,56,7,543,2,45}
# print(set2)
# print(set1 ^ set2)
#
# text = "Python"
# print(text[:1:-1])
'''Black and White:
Black: RGB(0, 0, 0)
White: RGB(255, 255, 255)

Blue and Yellow:
Blue: RGB(0, 0, 255)
Yellow: RGB(255, 255, 0)

Red and Cyan:
Red: RGB(255, 0, 0)
Cyan: RGB(0, 255, 255)

Green and Magenta:
Green: RGB(0, 255, 0)
Magenta: RGB(255, 0, 255)

Orange and Teal:
Orange: RGB(255, 165, 0)
Teal: RGB(0, 128, 128)

Purple and Lime:
Purple: RGB(128, 0, 128)
Lime: RGB(0, 255, 0)

Dark Gray and Light Gray:
Dark Gray: RGB(64, 64, 64)
Light Gray: RGB(192, 192, 192)

Brown and Sky Blue:
Brown: RGB(165, 42, 42)
Sky Blue: RGB(135, 206, 250)'''

#--------------------------MAP------------------------------
# numbers = ["3", "34", "64"]
# numbers = list(map(int, numbers))

# for i in range(len(numbers)):
#     numbers[i] = int(numbers[i])

# numbers[2] = numbers[2] + 1
# print(numbers[2])

# def sq(a):
#     return a*a
#
# num = [2,3,5,6,76,3,3,2]
# square = list(map(sq, num))
# print(square)
# num = [2,3,5,6,76,3,3,2]
# square = list(map(lambda x: x*x, num))
# print(square)


# def square(a):
#     return a*a
#
# def cube(a):
#     return a*a*a

# func = [square, cube]
# num = [2,3,5,6,76,3,3,2]
# for i in range(5):
#     val = list(map(lambda x:x(i), func))
#     print(val)

#--------------------------FILTER------------------------------
# list_1 = [1,2,3,4,5,6,7,8,9]
#
# def is_greater_5(num):
#     return num>5
#
# gr_than_5 = list(filter(is_greater_5, list_1))
# print(gr_than_5)
#____________________________REDUCE____________________________
from functools import reduce
import time
num = [1,2,3,4,2,10]
t1 = time.time()
num = reduce(lambda x,y:x+y, num)
print(num)
t2 = time.time()
print(t2-t1)
num = 1
for i in num:
    num = num + i
print(num)
t3 = time.time()
print(t3-t2)
print("HELLO WORLD")



# '''Pgmagick, Onepiece, naruto, Pyunit, Web2py, TurboGears, OpenCV'''
# for i in range(17):
#     x = bin(i)[2:].zfill(5)
#     print(x)
# asdf = b'Hello, World!'
# import requests
# url = "https://www.google.com"
# asd = requests.get(url)
# print(asd.text)
# import bisect
# a = [1,2,3,4,5,6,7,8,9]
# import Happiness as New_Year
# @gakshatb
# def NEW_Year(year):
#     def New_Beginning():
#         if year == 2024:
#             print("NEW YEAR")
#     return New_Beginning
# NEW_Year(2024)()
# print(New_Year.happiness())
# x = 25
# y = 40
# while y != 0:
#     temp = x & y
#     x = x ^ y
#     y = temp << 1
# print(x)
# def qsort(L):
#     if not L: return []
#     return qsort([x for x in L[1:] if x < L[0]]) + L[0:1] + qsort([x for x in L[1:] if x >= L[0]])
# def get_permutations(w):
#     if len(w) <= 1:
#         return set(w)
#     smaller = get_permutations(w[1:])
#     perms = set()
#     print(smaller)
#     for x in smaller:
#         for pos in range(0, len(x) + 1):
#             perm = x[:pos] + w[0] + x[pos:]
#             perms.add(perm)
#     return perms
# import pandas as pd
#
# help(pd.Series.loc)
# data = {'Name': ['A', 'G', 'R', 'A'],
#         'Age': [20, 21, 18, 19],
#         'ID': [1, 2, 3, 4]}
# df = pd.DataFrame(data, columns=['Name', 'Age', 'ID'])
# print(df.iat[0, 0])
def selectsort(l: list) -> list:
    n = len(l)
    for i in range(n):
        min_index = i
        min_value = l[i]
        for j in range(i + 1, n):
            if l[j] < min_value:
                min_index = j
                min_value = l[j]
        l[i], l[min_index] = l[min_index], l[i]


def insertionsort(l: list) -> list:
    n = len(l)
    for i in range(1, n):
        j = i
        while j > 0 and l[j - 1] > l[j]:
            l[j - 1], l[j] = l[j], l[j - 1]
            j -= 1


'''class Node:
    def __init__(self, v=None):
        self.value = v
        self.next = None
        return

    def isempty(self):
        if self.value == None:
            return (True)
        else:
            return (False)

    # recursive
    def append(self, v):
        # If current node is empty
        if self.isempty():
            self.value = v
        # If current node is last node of the list
        elif self.next == None:
            self.next = Node(v)
        # Else raverse to next node
        else:
            self.next.append(v)
        return

    # append, iterative
    def appendi(self, v):
        # if current node is empty
        if self.isempty():
            self.value = v
            return
        temp = self
        # Traverse the list to find the last node
        while temp.next != None:
            temp = temp.next
        temp.next = Node(v)
        return

    def insert(self, v):
        if self.isempty():
            self.value = v
            return
        newnode = Node(v)
        # Exchange values in self and newnode
        (self.value, newnode.value) = (newnode.value, self.value)
        # Switch links
        (self.next, newnode.next) = (newnode, self.next)
        return

    # delete, recursive
    def delete(self, v):
        # If list is empty
        if self.isempty():
            return
        # If v is the current node of the list
        if self.value == v:
            self.value = None
            if self.next != None:
                self.value = self.next.value
                self.next = self.next.next
            return
        else:
            if self.next != None:
                self.next.delete(v)
                if self.next.value == None:
                    self.next = None
        return

    def display(self):
        if self.isempty() == True:
            print('None')
        else:
            temp = self
            while temp != None:
                print(temp.value, end="  ")
                temp = temp.next'''


class Node:
    def __init__(self, data):
        self.value = data
        self.next = None
        return


class LinkedList:
    def __init__(self):
        self.head = None

    def isEmpty(self):
        return self.head is None

    def display(self):
        if self.isEmpty():
            print('None')
            return
        temp = self.head
        while temp is not None:
            print(temp.value, end=" -> ")
            temp = temp.next
        print("None")
        return

    def append(self, data):
        if self.isEmpty():
            self.head = Node(data)
            return
        temp = self.head
        while temp.next is not None:
            temp = temp.next
        temp.next = Node(data)
        return

    def delete(self, v):
        if self.isEmpty():
            print("None")
            return
        elif self.head.next == None:
            if self.head.value == v:
                self.head = None
            else:
                print("Not Exist")
        else:
            temp = self.head
            while temp.next is not None and temp.next.value != v:
                temp = temp.next
            if temp.next is None:
                print("Not Exist")
                return
            else:
                temp.next = temp.next.next
                return
        return


def answer():
    size = int(input("ENTER THE SIZE OF PATTERN: "))
    s = "abcdefghijklmnopqrstuvwxyz"

    def cal(i):
        print("-" * (size - i) * 2, end='')
        l, x = [], size
        while x > size - i + 1:
            l.append(s[x - 1])
            x -= 1
        l.append(s[x - 1])
        while x < size:
            l.append(s[x])
            x += 1
        print('-'.join(l), end='')
        print("-" * (size - i) * 2)

    for i in range(1, size + 1):
        cal(i)
    for i in range(size - 1, 0, -1):
        cal(i)
import requests
def get_html_response(url):
    """
  Fetches the HTML response of a given website.

  Args:
    url: The URL of the website to fetch.

  Returns:
    The HTML response as a string, or None if there was an error.
  """
    try:
        response = requests.get(url)
        response.raise_for_status()  # Raise an exception for bad status codes
        return response.text
    except requests.exceptions.RequestException as e:
        print(f"Error fetching URL: {e}")
        return None


# Example usage
url = "https://www.instagram.com/"
html_content = get_html_response(url)

if html_content:
    with open("instagram.html", "w", encoding="utf-8") as file:
        file.write(html_content)
    print(html_content)

import pytube

url = "https://www.youtube.com/watch?v=JGwWNGJdvx8"

video = pytube.YouTube(url)
video.streams.get_highest_resolution().download()
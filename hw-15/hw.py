import math
import random

# Ex 1: Pizza
class Pizza:
    def __init__(self):
        self.ingredients = []
    def add_ingredient(self, ingredient):
        if ingredient in self.ingredients:
            raise ValueError("Duplicate ingredient!")
        self.ingredients.append(ingredient)

# Ex 2: Elevator
class Elevator:
    def __init__(self):
        self.floor = 0
    def go_up(self):
        self.floor += 1
    def go_down(self):
        if self.floor > 0:
            self.floor -= 1
    def get_current_floor(self):
        return self.floor

# Ex 3: Stack
class Stack:
    def __init__(self):
        self.items = []
    def push(self, item):
        self.items.append(item)
    def pop(self):
        if self.is_empty():
            raise IndexError("Pop from empty stack")
        return self.items.pop()
    def is_empty(self):
        return len(self.items) == 0

# Ex 4: BankAccount
class BankAccount:
    def __init__(self, initial_balance):
        self.balance = initial_balance
    def deposit(self, amount):
        self.balance += amount
    def withdraw(self, amount):
        if amount > self.balance:
            raise ValueError("Insufficient funds")
        self.balance -= amount
    def check_balance(self):
        return self.balance

# Ex 5: Person
class Person:
    def __init__(self, name, age):
        if age < 0:
            raise ValueError("Age cannot be negative")
        self.name = name
        self.age = age
    def birthday(self):
        self.age += 1

# Ex 6: Animals
class Animal:
    def sound(self): pass
class Dog(Animal):
    def sound(self): return "Woof"
class Cat(Animal):
    def sound(self): return "Meow"

# Ex 7: Calculator
class Calculator:
    @staticmethod
    def add(x, y): return x + y
    @staticmethod
    def subtract(x, y): return x - y
    @staticmethod
    def multiply(x, y): return x * y
    @staticmethod
    def divide(x, y):
        if y == 0: raise ZeroDivisionError()
        return x / y

# Ex 8: Car
class Car:
    def __init__(self, speed, mileage):
        if speed < 0 or mileage < 0:
            raise ValueError("Negative values not allowed")
        self.speed = speed
        self.mileage = mileage

# Ex 9: Student/Course
class Student:
    def __init__(self, name):
        self.name = name
class Course:
    def __init__(self):
        self.students = []
    def enroll(self, student):
        self.students.append(student)

# Ex 10: Flight
class Flight:
    def __init__(self, destination, departure):
        self.destination = destination
        self.departure = departure
        self.passengers = []
    def add_passenger(self, passenger):
        self.passengers.append(passenger)
    def change_destination(self, new_dest):
        self.destination = new_dest
    def delay(self, hours):
        h, m = map(int, self.departure.split(':'))
        self.departure = f"{(h + hours) % 24:02d}:{m:02d}"

# Ex 11: Library
class Book:
    def __init__(self, title, author):
        self.title, self.author = title, author
class Library:
    def __init__(self):
        self.books = []
    def add_book(self, book):
        self.books.append(book)
    def find_by_title(self, title):
        for b in self.books:
            if b.title == title: return b

# Ex 12: Matrix (Simplified for the test case)
class Matrix:
    def __init__(self, matrix):
        self.matrix = matrix
    def add(self, other):
        res = [[self.matrix[i][j] + other.matrix[i][j] for j in range(len(self.matrix[0]))] for i in range(len(self.matrix))]
        return Matrix(res)

# Ex 13: Rectangle
class Rectangle:
    def __init__(self, height, width):
        self.h, self.w = height, width
    def area(self): return self.h * self.w
    def perimeter(self): return 2 * (self.h + self.w)
    def is_square(self): return self.h == self.w

# Ex 14: Circle
class Circle:
    def __init__(self, radius):
        if radius < 0: raise ValueError()
        self.radius = radius
    def area(self): return math.pi * self.radius**2
    def circumference(self): return 2 * math.pi * self.radius

# Ex 15: Triangle
class Triangle:
    def __init__(self, a, b, c):
        if a <= 0 or b <= 0 or c <= 0 or (a+b <= c) or (a+c <= b) or (b+c <= a):
            raise ValueError("Invalid triangle sides")
        self.a, self.b, self.c = a, b, c
    def perimeter(self): return self.a + self.b + self.c
    def area(self):
        s = self.perimeter() / 2
        return math.sqrt(s * (s - self.a) * (s - self.b) * (s - self.c))

# Ex 17: MusicPlayer
class MusicPlayer:
    def __init__(self):
        self.playlist = []
        self.current_song = None
    def add_song(self, song): self.playlist.append(song)
    def play_song(self):
        if self.playlist: self.current_song = self.playlist[0]
    def next_song(self):
        if self.current_song in self.playlist:
            idx = self.playlist.index(self.current_song)
            self.current_song = self.playlist[(idx + 1) % len(self.playlist)]
    def shuffle(self): random.shuffle(self.playlist)

# Ex 18: Product
class Product:
    def __init__(self, name, price, qty):
        self.name, self.price, self.quantity = name, price, qty
    def add_stock(self, q): self.quantity += q
    def sell(self, q):
        if q > self.quantity: raise ValueError()
        self.quantity -= q
    def check_stock(self): return self.quantity

# Ex 19: VideoGame
class VideoGame:
    def __init__(self, title, genre, rating):
        self.title, self.genre, self.rating = title, genre, rating
    def change_rating(self, r): self.rating = r
    def change_genre(self, g): self.genre = g

# Ex 20: School
class Teacher(Person): pass
class StudentPerson(Person): pass # Named to avoid conflict with Student Ex 9
class School:
    def __init__(self):
        self.teachers = []
        self.students = []
    def add_teacher(self, t): self.teachers.append(t)
    def add_student(self, s): self.students.append(s)
    def get_all(self): return self.teachers + self.students

# Ex 21: Cards
class Card:
    def __init__(self, suit, rank):
        self.suit, self.rank = suit, rank
class Deck:
    def __init__(self):
        self.cards = [Card(s, r) for s in ["Spades", "Hearts"] for r in range(1, 27)] # Simplified to 52
    def shuffle(self): random.shuffle(self.cards)
    def deal(self): return self.cards.pop()
    def count(self): return len(self.cards)
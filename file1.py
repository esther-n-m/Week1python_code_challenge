#personalized Greeting App 👋
#Create a program that asks for the user’s name and favorite color, then prints a personalized greeting like: “Hello, [Name]! Your favorite color, [Color], is awesome!”
user_name = input("What is your name? ")
favorite_color = input("What is your favorite color? ")
print(f"Hello, {user_name}! Your favorite color, {favorite_color}, is awesome!")

#Simple Quiz Game 🎮
#Create a multiple-choice quiz with questions about Python, movies, or any fun topic! Display scores at the end and allow the user to play again. 🏆
data_collection = input("What fuction is used to get user input? ") 
if data_collection == "input()" :
    print("correct")
else:
    print("Wrong! The correct answer is input()")
    
#another one ans
score = 0

print("Welcome to the Python Quiz! 🏆")

# Question 1
answer = input("Q1: What function is used to get user input? \n(a) scan() \n(b) input() \n(c) get() \nAnswer: ")
if answer.lower() == "b" or answer.lower() == "input()":
    print("Correct! 🎉")
    score += 1
else:
    print("Wrong! The correct answer is input()")

# Question 2
answer = input("Q2: Which keyword is used to create a function in Python? \n(a) def \n(b) func \n(c) function \nAnswer: ")
if answer.lower() == "a" or answer.lower() == "def":
    print("Correct! 🎉")
    score += 1
else:
    print("Wrong! The correct answer is def")

print(f"\nYour final score is {score}/2 🏆")


#attempt 2
score = 0
   #quiz 1
answer_1 = input("what is 7+7? \n(a)14 \n(b)16 \n(c)76")
if answer_1.lower() == "14" or answer_1.lower() == "a" :
       print("ur correct")
       score += 1
else:
       print("wrong")
  #quiz2
answer_2 = input("What is 2*2? \n(a)5 \n(b)4 (c)\n9 ")
if answer_2.lower() == "b" or answer_2.lower() == "4":
    print("correct")
    score+=1
else:
    print("wrong")
    
print(f"\nYour final score is {score}/2 🏆")

#Random Joke Generator 🤣
#Build a program that stores a list of jokes and randomly selects one to display every time the user runs it. Add a fun twist with jokes about Python or programming! 🐍💡
import random
# List of jokes 
jokes = [
    "Why do Python programmers wear glasses? Because they can’t C#! 👓",
    "I told my computer I needed a break, and it said: 'No problem, I’ll go to sleep.' ",
    "Why was the JavaScript developer sad? Because he didn’t Node how to Express himself. ",
    "What do you call 8 hobbits? A hobbyte. ",
    "Python: 'I have no class!'  OOP languages: 'Shame...' ",
    "Why did the programmer quit his job? Because he didn’t get arrays. ",
    "What’s a Python’s favorite snack? Bytes! ",
]

# Randomly select a joke
joke = random.choice(jokes)

# Display the joke
print("🤣 Random Joke of the Day 🤣\n")
print(joke)

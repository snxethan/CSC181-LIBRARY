I just chose to do all of them.


import random

def evenOrOdd(num):
    if num % 2 == 0:
        return "Even"
    else:
        return "Odd"
   

def calculator(num1, num2, operator):
    if operator == "+":
        return num1 + num2
    elif operator == "-":
        return num1 - num2
    elif operator == "*":
        return num1 * num2
    elif operator == "/":
        if num2 != 0:
            return num1 / num2
        else:
            return "you cant divide by zero"
    elif operator == "%":
        if num2 != 0:
            return num1 % num2
        else:
            return "you cant divide by zero"
    else:
        return "invalid operator"
   

def numberGuess(guess):
    minLimit = random.randint(1,500)
    maxLimit = random.randint(501,1000)
    randomNum = random.randint(minLimit,maxLimit)
    if(guess == randomNum):
        return True
    else:
        return False
   
def guessingGameLoop():
    while True:
        guess = int(input("Enter a number between 1 and 1000: "))
        if numberGuess(guess):
            print("Congratulations! You guessed the correct number!")
            break
        else:
            print("Wrong guess. Try again!")
   

def passwordChecker(password):
    if len(password) < 8:
        return "Password must be at least 8 characters long"
    elif not any(char.isupper() for char in password):
        return "Password must contain at least one uppercase letter"
    elif not any(char.islower() for char in password):
        return "Password must contain at least one lowercase letter"
    elif not any(char.isdigit() for char in password):
        return "Password must contain at least one digit"
    else:
        return "Password is valid"
   

def palindromeChecker(word):
    newWord = word.replace(" ", "").lower()
    if(newWord == newWord[::-1]): ## [::-1] reverses the string
        return True
    else:
        return False
   
def largestNum(numbers):
    if len(numbers) == 0:
        return None
    largest = numbers[0]
    for num in numbers:
        if num > largest:
            largest = num
    return largest

def wordCounter(sentence):
    words = sentence.split()
    wordCount = {}
    for word in words:
        if word in wordCount:
            wordCount[word] += 1
        else:
            wordCount[word] = 1
    return wordCount
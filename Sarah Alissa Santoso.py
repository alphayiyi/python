import random
import time

reasons = [
    "Because it's too snakey? 🐍",
    "Because you secretly prefer Excel formulas? 📊",
    "Because you think Java is more attractive? ☕",
    "Because you're scared of indentation? 😅",
    "Because deep down… you love suffering with manual work? 🔧"
]

print("Interrogating Sarah about Python...\n")

for i in range(5):
    time.sleep(2)
    print(f"Question {i+1}: Sarah, why don’t you want to learn Python?")
    time.sleep(2)
    print("Is it...", random.choice(reasons), "\n")

print("Me: OK Sarah, fine... but one day, Python will come for you. 🐍😉")

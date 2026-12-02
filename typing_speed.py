import time
import random

paragraphs = [
    "Practice makes a man perfect.",
    "Python is a powerful programming language.",
    "Typing fast helps you save time.",
    "Discipline leads to success.",
    "Focus is the key to productivity."
]


def calculate_wpm(typed_text, time_sec):
    words = len(typed_text) / 5
    minutes = time_sec / 60
    return words / minutes


def calculate_accuracy(original_text, typed_text):
    correct = 0
    for i in range(min(len(original_text), len(typed_text))):
        if original_text[i] == typed_text[i]:
            correct += 1
    return (correct / len(original_text)) * 100


original = random.choice(paragraphs)
print("\nType the following paragraph:\n")
print(original)

input("\nPress Enter to start typing...")

# Input validation: ask again if nothing was typed
while True:
    start_time = time.time()
    typed = input("\nStart typing:\n")
    end_time = time.time()
    if typed.strip() == "":
        print("You did not type anything. Please try again.")
    else:
        break

time_taken = end_time - start_time
wpm = calculate_wpm(typed, time_taken)
accuracy = calculate_accuracy(original, typed)

print("\n----- Result -----")
print(f"Time Taken: {round(time_taken, 2)} seconds")
print(f"WPM: {round(wpm, 2)}")
print(f"Accuracy: {round(accuracy, 2)}%")

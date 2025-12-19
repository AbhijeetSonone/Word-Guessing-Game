import random 

easy_words = [
    "cat", "dog", "sun", "ball", "tree", "book", "fish", "milk", "car", "hat", "bat", "pen", "bed", "apple", "bird", "chair", "water", "house", "green", "bread", "smile", "clock", "river", "phone", "table", "grass", "spoon", "light", "cloud", "sugar", "stone", "shoe", "rain", "star", "cake"
]

medium_words = [
    "planet", "computer", "bicycle", "library", "kitchen", "blanket", "window", "forest", "mountain", "village", "camera", "airport", "diamond", "guitar", "hospital", "teacher", "sandwich", "language", "weather", "heather", "mirror", "bottle", "message", "history", "journey", "pattern", "rainbow", "candle", "garden", "rocket", "theater","pocket", "laptop", "subway", "castle" 
    ]

hard_words = [
    "algorithm", "philosophy", "enterpreneur", "architecture", "bureaucracy", "cryptocurrency", "psychology", "exaggeration", "vulnerability", "encyclopedia", "astrophysics", "camouflage", "miscellaneous", "pronunciation", "preseverance", "responsibility", "subconscious", "sustainability", "equilibrium", "biotechnology", "hullucination", "circumference", "metamorphosis", "electrification", "synchronization", "disproportionate", "rehabilitation", "transcendental", "unprecedented"
]

print("Welcome to the password guessing game!")
print("Choose a difficulty level : Easy, Medium, Hard")

level = input('Enter difficulty : ').lower()
if level =="easy":
    secret = random.choice(easy_words)

elif level =="medium":
    secret = random.choice(medium_words)

elif level =="hard":
    secret = random.choice(hard_words)

else:
    print("Invalid choice. Defaulting to easy level")
    secret = random.choice(easy_words)

attempts = 0
print("\nGuess the secret password")

while True:
    guess = input("Enter your guess: ").lower()
    attempts += 1

    if guess == secret:
        print(f'Congractulations! You guessed it in {attempts} attempts')
        break

    hint = " "

    for i in range(len(secret)):
        if i < len(guess) and guess[i] == secret [i]:
            hint += guess[i]

        else:
            hint += "_"

    print("Hint: ", hint)

print("Game Over")
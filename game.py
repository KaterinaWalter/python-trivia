# LIST of all trivia questions 
# Each question is a DICTIONARY
trivia = [
            {
                'question': 'Which type is super effective on ⚡️ ELECTRIC ⚡️?',
                'answer': 'ground',
                'options': ['ground', 'grass', 'water']
            },
            {
                'question': 'Which type is super effective on 💧 WATER 💧?',
                'answer': 'electric',
                'options': ['electric', 'fire', 'steel'] 
            }
]

# TO DO: Define functions to ask questions & compute score


# GAME LOOP: Call your functions below
def main():
    print("Starting a new Trivia game...")
    user_name = input("Enter your name: ")
    print(f"Welcome, {user_name}!")

main()

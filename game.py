# LIST of all trivia questions 
# Each individual question is a DICTIONARY
trivia = [
            {
                'question': 'Which type is super effective on ⚡️ ELECTRIC?',
                'answer': 'ground',
                'options': ['ground', 'grass', 'water']
            },
            {
                'question': 'Which type is super effective on 💧 WATER?',
                'answer': 'electric',
                'options': ['electric', 'fire', 'steel'] 
            }
]

# Function to run for each question
def ask_q(question, answer, options):
    is_correct = False;
    # 1. Display the question
    print(question)
    # 2. Display all the options
    # 3. Take user input
    # 4. Check if user input matches correct answer
    return is_correct

# GAME LOOP: Call your functions below
def main():
    print("Starting Pokemon Trivia...")
    user_name = input("Enter your name: ")
    print(f"Welcome, trainer {user_name}!")
    # Test out your ask_q function
    for q in trivia:
        question = q['question']
        answer = q['answer']
        options = q['options']
        ask_q(question, answer, options)

main()

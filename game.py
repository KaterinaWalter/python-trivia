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

# Function to display question & get answer
def ask_q(question, answer, options):
    is_correct = False;
    # Display the question & options
    print(question)
    # Take user input
    # Check if user input matches correct answer
    return is_correct

# GAME LOOP: Call your functions below
def main():
    print("Starting a new Trivia game...")
    user_name = input("Enter your name: ")
    print(f"Welcome, {user_name}!")
    # Test out your ask_q function
    for q in trivia:
        question = q['question']
        answer = q['answer']
        options = q['options']
        ask_q(question, answer, options)

main()

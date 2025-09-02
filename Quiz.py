import random

questions = (
    "Which is the largest desert in the world?",
    "What is the capital city of Canada?",
    "Mount Everest lies on the border of which two countries?",
    "Who was the first President of the United States?",
    "In which year did India gain independence?",
    "Who discovered the sea route to India in 1498?",
    "What is the chemical symbol of Gold?",
    "Which planet is known as the 'Red Planet'?",
    "Who proposed the theory of relativity?",
    "Who wrote the play 'Romeo and Juliet'?",
    "The painting 'Mona Lisa' was made by which artist?",
    "Which country won the FIFA World Cup 2022?",
    "Who is known as the 'God of Cricket'?",
    "In which sport is the term 'checkmate' used?",
    "Which is the smallest country in the world by area?"
)

options = (
    ("A. Sahara", "B. Gobi", "C. Kalahari", "D. Antarctic"),
    ("A. Toronto", "B. Ottawa", "C. Vancouver", "D. Montreal"),
    ("A. India and Nepal", "B. China and Nepal", "C. India and Bhutan", "D. Nepal and Bhutan"),
    ("A. George Washington", "B. Abraham Lincoln", "C. John Adams", "D. Thomas Jefferson"),
    ("A. 1942", "B. 1945", "C. 1947", "D. 1950"),
    ("A. Ferdinand Magellan", "B. Vasco da Gama", "C. Christopher Columbus", "D. Marco Polo"),
    ("A. Au", "B. Ag", "C. Pb", "D. Fe"),
    ("A. Jupiter", "B. Venus", "C. Mars", "D. Saturn"),
    ("A. Isaac Newton", "B. Albert Einstein", "C. Galileo Galilei", "D. Nikola Tesla"),
    ("A. William Shakespeare", "B. Charles Dickens", "C. Homer", "D. Leo Tolstoy"),
    ("A. Vincent van Gogh", "B. Pablo Picasso", "C. Leonardo da Vinci", "D. Michelangelo"),
    ("A. Argentina", "B. France", "C. Brazil", "D. Germany"),
    ("A. Brian Lara", "B. Sachin Tendulkar", "C. Virat Kohli", "D. Don Bradman"),
    ("A. Chess", "B. Polo", "C. Billiards", "D. Fencing"),
    ("A. Monaco", "B. Nauru", "C. Vatican City", "D. San Marino")
)

answers = ("D", "B", "B", "A", "C", "B", "A", "C", "B", "A", "C", "A", "B", "A", "C")

quiz = list(zip(questions, options, answers))
random.shuffle(quiz)

score = 0
correct_list = []
incorrect_list = []

for question, option_set, answer in quiz:
    print("------------------------------------")
    print(question)
    for opt in option_set:
        print(opt)
    guess = input("Enter your answer: ").upper()
    if guess in ("A", "B", "C", "D"):
        if guess == answer:
            print("Yes, you got it right!")
            score += 1
            correct_list.append((question, guess))
        else:
            print("No! The right answer is " + answer)
            incorrect_list.append((question, guess, answer))
    else:
        print("Enter a valid option.")

print("\n========== RESULTS ==========")
print(f"Your final score is: {score}/{len(quiz)}\n")

print("✅ Correct Answers:")
for q, g in correct_list:
    print(f"- {q} (Your Answer: {g})")

print("\n❌ Incorrect Answers:")
for q, g, a in incorrect_list:
    print(f"- {q} (Your Answer: {g}, Correct Answer: {a})")

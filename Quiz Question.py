from Question import Question

my_questions = [
    "What colour is the Lily?\n (a) white\n (b) yellow\n (c) black\n\n",
    "What colour is the Rose?\n (a) yellow\n (b) blue\n (c) red\n\n",
    "What colour is the Tulip?\n (a) brown\n (b) yellow\n (c) cyan\n\n"
]

answers = [
    Question(my_questions[0], "a"),
    Question(my_questions[1], "c"),
    Question(my_questions[2], "b")
]
def run_test():
    score = 0
    for question in answers:
        answer = input(question.prompt)
        if answer == question.answer:
            score += 1
    print("you got " + str(score) + "/" + str(len(answers)) + " right")

run_test()

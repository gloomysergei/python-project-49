import prompt
import random


def verifies_number():
    print('Answer "yes" if the number is even, otherwise answer "no".')
    number = random.randint(1, 100)
    question = prompt.string(f'Question: {number}')
    print(f'Your answer: {question}\n')

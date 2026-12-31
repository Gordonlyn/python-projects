"""
File: exam_designer.py
Author: Yinan Gordon Liu
----------------------------
This is an advanced, custom extension of the Khansole Academy program.
Instead of testing users on fixed arithmetic types, this program allows
the user to design their own personalized exam paper.

I use list here for me do DIY the question paper.

One example question deck:
==================================
What is 85 + 95?
Your answer: 180
Correct! Your '+' streak is now 2/3.
Operator '+': 2/3
Operator '-': 0/3
Operator '//': 0/3
==================================
"""

import random

CORRECT_QUESTIONS_REQUIRED = 3
LOWER_LIMIT = 10
UPPER_LIMIT = 99


def exam_is_finished(correct_answer_list):
    """
    This helper function helps to check whether I've got every operation correct for 3 times in a row.

    For example, if
    Operator '+': 3/3
    Operator '-': 3/3
    Operator '//': 3/3
    Then , it will send the congratulation word.
    """
    for score in correct_answer_list:
        if score < CORRECT_QUESTIONS_REQUIRED:
            return False
    return True

def main():
    print("Welcome to Khansole Academy Exam Designer! You can train yourself on whatever questions you like.")
    print("Available operations: +, -, *, //, %, /")
    print("As long as you can get three answers correct in a row respectively, you can pass the exam.")
    print("--------------------------------------------------")

    question_type_list = [] #This list helps to set the question bank.
    while True:
        operation_sign = input("Enter an operation sign to add into the training list (or press Enter to start the exam): ")
        if operation_sign == "":
            if question_type_list:
                break
            print("Add at least one operation first.")
            continue
        if operation_sign in ["+", "-", "*", "//", "%", "/"]:
            question_type_list.append(operation_sign)
            print(f"Added '{operation_sign}' to your exam.")
        else:
            print("Invalid operation sign. Please try again.")

    correct_numbers_list = [] #This list helps to find out how many answers I've gotten right.
    for i in range(len(question_type_list)):
        correct_numbers_list.append(0)

    while not exam_is_finished(correct_numbers_list):
        for i in range(len(question_type_list)):
            print(f"Operation '{question_type_list[i]}': {correct_numbers_list[i]}/{CORRECT_QUESTIONS_REQUIRED}")
        print("==================================")

        random_index = random.randint(0, len(question_type_list) - 1)
        while correct_numbers_list[random_index] >= CORRECT_QUESTIONS_REQUIRED:
            random_index = random.randint(0, len(question_type_list) - 1)
        operation_sign = question_type_list[random_index]

        first_number = random.randint(LOWER_LIMIT, UPPER_LIMIT)
        second_number = random.randint(LOWER_LIMIT, UPPER_LIMIT)

        if operation_sign == "+":
            correct_answer = first_number + second_number
        elif operation_sign == "-":
            correct_answer = first_number - second_number
        elif operation_sign == "*":
            correct_answer = first_number * second_number
        elif operation_sign == "//":
            correct_answer = first_number // second_number
        elif operation_sign == "%":
            correct_answer = first_number % second_number
        elif operation_sign == "/":

            correct_answer = round(first_number / second_number, 2)
            print("(Round your answer to 2 decimal places if necessary)")

        print(f"What is {first_number} {operation_sign} {second_number}?")
        user_answer = float(input("Your answer: "))

        if user_answer == correct_answer:
            correct_numbers_list[random_index] += 1
            print(f"Correct! Your correct answer number in '{operation_sign}' is now {correct_numbers_list[random_index]}/{CORRECT_QUESTIONS_REQUIRED}.")
        else:
            correct_numbers_list[random_index] = 0
            print(f"Incorrect. The expected answer was {correct_answer}.")
            print(f"Your correct number answer in'{operation_sign}' has been reset to 0.\n")

    print()
    print("Congratulations! You have mastered all selected operations on your DIY exam paper!")


if __name__ == '__main__':
    main()

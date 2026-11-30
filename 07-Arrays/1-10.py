###
# Prints test statistics
#
test_results = [
    False, True, False, True, True,
    True, True, False, True, True,
    False, True, True, True, False
]

# calculates the number of test questions
question_number = len(test_results)
correct_answers = 0
incorrect_answers = 0
for answer in test_results:
    if bool(answer):
        correct_answers += 1
    elif not bool(answer):
        incorrect_answers += 1

print('TEST STATISTICS')
print('===============')
print('Numbers of questions:', question_number)
print('Numbers of correct answers:', correct_answers)
print('Numbers of incorrect answers:', incorrect_answers)
print('Percentage of correct anwsers:', float(correct_answers / (correct_answers + incorrect_answers) * 100), '%')
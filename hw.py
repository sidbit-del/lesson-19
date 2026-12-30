empty_list = []
print(empty_list)

scores = [84, 77, 100, 67, 72]
print("Student scores:", scores)
 
sample_scores = [10, 20, 30] * 2
print("Repeated Sample scores:", sample_scores)
 
print("Number of scores:", len(scores))
 
print("First score:", scores[0])
print("Last score:", scores[-1])
 
first_three_scores = scores[0:3]
print("First three scores:", first_three_scores)
 
reversed_scores = scores[::-1]
print("Reversed scores:", reversed_scores)
 
def match_scores(score_list):
    count = 0
    matched_scores = []
 
    for score in score_list:
        score_text = str(score)
 
        if len(score_text) > 1 and score_text[0] == score_text[-1]:
            count += 1
            matched_scores.append(score)
 
    print("scores with first and last digit same:", matched_scores)
    return count
 
same_digit_count = match_scores([88, 72, 99, 65, 77])
print("Number of matching scores:", same_digit_count)
 
total = 0
 
for score in scores:
    total += score
 
average = total / len(scores)
 
print("Sum of scores:", total)
print("Average scores:", average)
 
scores.sort()
 
print("Smallest score is:", scores[0])
print("Largest score is:", scores[-1])
 
print("")
print("===== student scores list analyzer =====")
print("Sorted scores:", scores)
print("Total scores:", total)
print("Average scores:", average)
print("Lowest score:", scores[0])
print("Highest score:", scores[-1])
print("=======================================")

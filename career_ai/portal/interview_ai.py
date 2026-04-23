def evaluate_answer(answer):
    keywords = ["team","project","experience","skill"]
    score = 0

    for k in keywords:
        if k in answer.lower():
            score += 2

    return score
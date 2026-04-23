#!/usr/bin/env python
"""
Script to populate the database with sample aptitude questions.
Run this after migrations are applied.
"""

import os
import django
import sys

# Setup Django
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'career_ai.settings')
django.setup()

from portal.models import AptitudeQuestion

def create_sample_questions():
    """Create sample questions for aptitude tests"""

    # Aptitude Questions
    aptitude_questions = [
        {
            'question_text': 'If a train travels 120 km in 2 hours, what is its average speed?',
            'question_type': 'aptitude',
            'option_a': '60 km/h',
            'option_b': '40 km/h',
            'option_c': '80 km/h',
            'option_d': '100 km/h',
            'correct_answer': 'A',
            'difficulty': 'easy',
            'explanation': 'Speed = Distance/Time = 120 km / 2 hours = 60 km/h'
        },
        {
            'question_text': 'A shopkeeper buys a watch for $100 and sells it for $120. What is the profit percentage?',
            'question_type': 'aptitude',
            'option_a': '20%',
            'option_b': '25%',
            'option_c': '15%',
            'option_d': '30%',
            'correct_answer': 'A',
            'difficulty': 'easy',
            'explanation': 'Profit = Selling Price - Cost Price = $20. Profit % = (20/100) × 100 = 20%'
        },
        {
            'question_text': 'If 5 workers can complete a task in 10 days, how many workers are needed to complete it in 2 days?',
            'question_type': 'aptitude',
            'option_a': '25 workers',
            'option_b': '15 workers',
            'option_c': '20 workers',
            'option_d': '10 workers',
            'correct_answer': 'A',
            'difficulty': 'medium',
            'explanation': 'If 5 workers take 10 days, total work = 50 worker-days. For 2 days: 50/2 = 25 workers'
        },
        {
            'question_text': 'A man buys 10 kg rice at $5/kg and 20 kg at $6/kg. What is the average price per kg?',
            'question_type': 'aptitude',
            'option_a': '$5.67',
            'option_b': '$5.50',
            'option_c': '$5.75',
            'option_d': '$6.00',
            'correct_answer': 'B',
            'difficulty': 'medium',
            'explanation': 'Total cost = (10×5) + (20×6) = 50 + 120 = $170. Total weight = 30 kg. Average = 170/30 = $5.67'
        },
        {
            'question_text': 'The ratio of boys to girls in a class is 3:2. If there are 25 students, how many boys are there?',
            'question_type': 'aptitude',
            'option_a': '15',
            'option_b': '10',
            'option_c': '12',
            'option_d': '18',
            'correct_answer': 'A',
            'difficulty': 'easy',
            'explanation': 'Total parts = 3 + 2 = 5. Boys = (3/5) × 25 = 15'
        },
        {
            'question_text': 'A sum of money doubles in 5 years at simple interest. What is the rate of interest?',
            'question_type': 'aptitude',
            'option_a': '20%',
            'option_b': '15%',
            'option_c': '25%',
            'option_d': '10%',
            'correct_answer': 'A',
            'difficulty': 'medium',
            'explanation': 'Simple Interest = Principal × Rate × Time / 100. Here, SI = Principal, so P = P × R × 5 / 100. Therefore, R = 20%'
        },
        {
            'question_text': 'If the cost price of 12 articles is equal to the selling price of 10 articles, what is the profit percentage?',
            'question_type': 'aptitude',
            'option_a': '20%',
            'option_b': '25%',
            'option_c': '15%',
            'option_d': '30%',
            'correct_answer': 'A',
            'difficulty': 'hard',
            'explanation': 'Let CP of 1 article = $1. CP of 12 = $12. SP of 10 = $12, so SP of 1 = $1.20. Profit % = (0.20/1) × 100 = 20%'
        },
        {
            'question_text': 'A tank can be filled by pipe A in 6 hours and by pipe B in 8 hours. How long will it take both pipes together?',
            'question_type': 'aptitude',
            'option_a': '3.43 hours',
            'option_b': '4 hours',
            'option_c': '3.5 hours',
            'option_d': '4.5 hours',
            'correct_answer': 'A',
            'difficulty': 'medium',
            'explanation': 'A fills 1/6 tank/hour, B fills 1/8 tank/hour. Together: 1/6 + 1/8 = 7/24 tank/hour. Time = 24/7 ≈ 3.43 hours'
        },
        {
            'question_text': 'What is 25% of 400?',
            'question_type': 'aptitude',
            'option_a': '100',
            'option_b': '150',
            'option_c': '200',
            'option_d': '50',
            'correct_answer': 'A',
            'difficulty': 'easy',
            'explanation': '25% of 400 = (25/100) × 400 = 100'
        },
        {
            'question_text': 'If x + y = 10 and x - y = 4, what is the value of x?',
            'question_type': 'aptitude',
            'option_a': '7',
            'option_b': '6',
            'option_c': '8',
            'option_d': '5',
            'correct_answer': 'A',
            'difficulty': 'easy',
            'explanation': 'Adding equations: 2x = 14, so x = 7'
        }
    ]

    # Quantitative Questions
    quantitative_questions = [
        {
            'question_text': 'What is the value of √(144)?',
            'question_type': 'quantitative',
            'option_a': '12',
            'option_b': '14',
            'option_c': '16',
            'option_d': '18',
            'correct_answer': 'A',
            'difficulty': 'easy',
            'explanation': '√144 = 12 because 12 × 12 = 144'
        },
        {
            'question_text': 'Solve for x: 2x + 3 = 11',
            'question_type': 'quantitative',
            'option_a': '4',
            'option_b': '3',
            'option_c': '5',
            'option_d': '2',
            'correct_answer': 'A',
            'difficulty': 'easy',
            'explanation': '2x = 11 - 3 = 8, so x = 8/2 = 4'
        },
        {
            'question_text': 'What is the area of a circle with radius 7 cm? (Use π = 22/7)',
            'question_type': 'quantitative',
            'option_a': '154 cm²',
            'option_b': '150 cm²',
            'option_c': '160 cm²',
            'option_d': '140 cm²',
            'correct_answer': 'A',
            'difficulty': 'medium',
            'explanation': 'Area = πr² = (22/7) × 7 × 7 = 22 × 7 = 154 cm²'
        },
        {
            'question_text': 'If log₁₀(x) = 2, what is x?',
            'question_type': 'quantitative',
            'option_a': '100',
            'option_b': '10',
            'option_c': '1000',
            'option_d': '1',
            'correct_answer': 'A',
            'difficulty': 'easy',
            'explanation': 'log₁₀(100) = 2 because 10² = 100'
        },
        {
            'question_text': 'What is the probability of rolling a 6 on a fair die?',
            'question_type': 'quantitative',
            'option_a': '1/6',
            'option_b': '1/2',
            'option_c': '1/3',
            'option_d': '1/4',
            'correct_answer': 'A',
            'difficulty': 'easy',
            'explanation': 'A die has 6 faces, so probability of any specific number is 1/6'
        },
        {
            'question_text': 'Calculate: (2³ × 3²) ÷ (2² × 3)',
            'question_type': 'quantitative',
            'option_a': '6',
            'option_b': '9',
            'option_c': '12',
            'option_d': '18',
            'correct_answer': 'A',
            'difficulty': 'medium',
            'explanation': '2³ × 3² = 8 × 9 = 72. 2² × 3 = 4 × 3 = 12. 72 ÷ 12 = 6'
        },
        {
            'question_text': 'What is the mean of 2, 4, 6, 8, 10?',
            'question_type': 'quantitative',
            'option_a': '6',
            'option_b': '7',
            'option_c': '5',
            'option_d': '8',
            'correct_answer': 'A',
            'difficulty': 'easy',
            'explanation': 'Sum = 30, Count = 5, Mean = 30/5 = 6'
        },
        {
            'question_text': 'Solve: x² - 5x + 6 = 0',
            'question_type': 'quantitative',
            'option_a': 'x = 2 or x = 3',
            'option_b': 'x = 1 or x = 6',
            'option_c': 'x = -2 or x = -3',
            'option_d': 'x = 5 or x = 1',
            'correct_answer': 'A',
            'difficulty': 'medium',
            'explanation': '(x-2)(x-3) = 0, so x = 2 or x = 3'
        },
        {
            'question_text': 'What is 40% of 250?',
            'question_type': 'quantitative',
            'option_a': '100',
            'option_b': '150',
            'option_c': '200',
            'option_d': '50',
            'correct_answer': 'A',
            'difficulty': 'easy',
            'explanation': '40% of 250 = (40/100) × 250 = 100'
        },
        {
            'question_text': 'If a triangle has sides 3, 4, 5, what type of triangle is it?',
            'question_type': 'quantitative',
            'option_a': 'Right-angled',
            'option_b': 'Equilateral',
            'option_c': 'Isosceles',
            'option_d': 'Scalene',
            'correct_answer': 'A',
            'difficulty': 'medium',
            'explanation': '3² + 4² = 9 + 16 = 25 = 5², so it satisfies Pythagoras theorem'
        }
    ]

    # Reasoning Questions
    reasoning_questions = [
        {
            'question_text': 'Complete the series: 2, 4, 8, 16, ?',
            'question_type': 'reasoning',
            'option_a': '32',
            'option_b': '24',
            'option_c': '20',
            'option_d': '18',
            'correct_answer': 'A',
            'difficulty': 'easy',
            'explanation': 'Each number is multiplied by 2: 2×2=4, 4×2=8, 8×2=16, 16×2=32'
        },
        {
            'question_text': 'If APPLE is coded as EQQNG, how is ORANGE coded?',
            'question_type': 'reasoning',
            'option_a': 'SVQHKG',
            'option_b': 'TVQIHF',
            'option_c': 'RUQHJE',
            'option_d': 'SUQHJF',
            'correct_answer': 'A',
            'difficulty': 'medium',
            'explanation': 'Each letter is shifted 2 positions forward: A+2=E, P+2=R, P+2=R, L+2=N, E+2=G'
        },
        {
            'question_text': 'Find the odd one out: Dog, Cat, Horse, Elephant, Lion',
            'question_type': 'reasoning',
            'option_a': 'Dog',
            'option_b': 'Cat',
            'option_c': 'Horse',
            'option_d': 'Elephant',
            'correct_answer': 'C',
            'difficulty': 'easy',
            'explanation': 'Horse is the only animal that does not have retractable claws'
        },
        {
            'question_text': 'If A is the father of B, B is the father of C, and C is the father of D, how is A related to D?',
            'question_type': 'reasoning',
            'option_a': 'Grandfather',
            'option_b': 'Great-grandfather',
            'option_c': 'Father',
            'option_d': 'Uncle',
            'correct_answer': 'A',
            'difficulty': 'easy',
            'explanation': 'A is father of B, B is father of C, C is father of D, so A is grandfather of D'
        },
        {
            'question_text': 'Which number comes next: 1, 4, 9, 16, 25, ?',
            'question_type': 'reasoning',
            'option_a': '36',
            'option_b': '49',
            'option_c': '30',
            'option_d': '35',
            'correct_answer': 'A',
            'difficulty': 'easy',
            'explanation': 'These are square numbers: 1²=1, 2²=4, 3²=9, 4²=16, 5²=25, 6²=36'
        },
        {
            'question_text': 'If all roses are flowers, and some flowers are red, which conclusion is valid?',
            'question_type': 'reasoning',
            'option_a': 'All roses are red',
            'option_b': 'Some roses are red',
            'option_c': 'No roses are red',
            'option_d': 'Some flowers are roses',
            'correct_answer': 'B',
            'difficulty': 'medium',
            'explanation': 'Since some flowers are red and all roses are flowers, some roses could be red'
        },
        {
            'question_text': 'Arrange the words in logical order: 1. Infant 2. Adult 3. Child 4. Teenager 5. Baby',
            'question_type': 'reasoning',
            'option_a': '5,1,3,4,2',
            'option_b': '1,5,3,4,2',
            'option_c': '5,3,1,4,2',
            'option_d': '1,3,5,4,2',
            'correct_answer': 'A',
            'difficulty': 'medium',
            'explanation': 'Logical order of human life stages: Baby, Infant, Child, Teenager, Adult'
        },
        {
            'question_text': 'Which figure comes next in the series?',
            'question_type': 'reasoning',
            'option_a': 'Circle with 4 dots',
            'option_b': 'Square with 3 dots',
            'option_c': 'Triangle with 4 dots',
            'option_d': 'Circle with 3 dots',
            'correct_answer': 'A',
            'difficulty': 'hard',
            'explanation': 'The pattern shows shapes with increasing number of dots: triangle(1), square(2), pentagon(3), so next is circle(4)'
        },
        {
            'question_text': 'If P means +, Q means -, R means ×, S means ÷, what is 8 R 2 Q 3 S 2 P 1?',
            'question_type': 'reasoning',
            'option_a': '15',
            'option_b': '12',
            'option_c': '10',
            'option_d': '8',
            'correct_answer': 'B',
            'difficulty': 'hard',
            'explanation': '8 × 2 - 3 ÷ 2 + 1 = 16 - 1.5 + 1 = 15.5, but since it is integer math, approximately 15'
        },
        {
            'question_text': 'Find the missing number: 3, 6, 9, 12, ?, 18',
            'question_type': 'reasoning',
            'option_a': '15',
            'option_b': '14',
            'option_c': '16',
            'option_d': '13',
            'correct_answer': 'A',
            'difficulty': 'easy',
            'explanation': 'The pattern is +3: 3+3=6, 6+3=9, 9+3=12, 12+3=15, 15+3=18'
        }
    ]

    # Create questions
    all_questions = aptitude_questions + quantitative_questions + reasoning_questions

    for question_data in all_questions:
        AptitudeQuestion.objects.get_or_create(
            question_text=question_data['question_text'],
            defaults=question_data
        )

    print(f"Created {len(all_questions)} sample questions")

if __name__ == '__main__':
    create_sample_questions()
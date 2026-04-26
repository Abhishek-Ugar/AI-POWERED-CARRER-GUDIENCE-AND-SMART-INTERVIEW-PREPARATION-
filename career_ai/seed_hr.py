import os
import django
import sys

sys.path.append(os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'career_ai.settings')
django.setup()

from portal.models import AptitudeQuestion

HR_QUESTION_BANK = [
    {
        'prompt': 'When asked about a weak area, which response is best?',
        'options': [
            {'key': 'A', 'text': 'Say you have no weaknesses.'},
            {'key': 'B', 'text': 'Share a real weakness and explain how you improve it.'},
            {'key': 'C', 'text': 'Blame the team for any past mistakes.'},
            {'key': 'D', 'text': 'Mention a strength disguised as a weakness.'},
        ],
        'answer': 'B'
    },
    {
        'prompt': 'What is the best way to answer a question about a team conflict?',
        'options': [
            {'key': 'A', 'text': 'Describe the conflict in detail and explain what you learned.'},
            {'key': 'B', 'text': 'Avoid talking about it and move to another topic.'},
            {'key': 'C', 'text': 'Blame the other person entirely.'},
            {'key': 'D', 'text': 'Say you never had a conflict.'},
        ],
        'answer': 'A'
    },
    {
        'prompt': 'Which answer is strongest when explaining why you want this job?',
        'options': [
            {'key': 'A', 'text': 'Talk about salary and benefits first.'},
            {'key': 'B', 'text': 'Explain how your skills and goals align with the role.'},
            {'key': 'C', 'text': 'Say you just need any job.'},
            {'key': 'D', 'text': 'Give a vague answer with few specifics.'},
        ],
        'answer': 'B'
    },
    {
        'prompt': 'How should you respond if you do not understand a question?',
        'options': [
            {'key': 'A', 'text': 'Answer anyway to avoid silence.'},
            {'key': 'B', 'text': 'Ask the interviewer to clarify the question.'},
            {'key': 'C', 'text': 'Stay quiet until they move on.'},
            {'key': 'D', 'text': 'Change the subject to something you know.'},
        ],
        'answer': 'B'
    },
    {
        'prompt': 'When asked to describe a gap in your resume, what is best?',
        'options': [
            {'key': 'A', 'text': 'Hide it and hope they do not ask.'},
            {'key': 'B', 'text': 'Explain it honestly and focus on what you learned.'},
            {'key': 'C', 'text': 'Say you were simply not working because you did not want to.'},
            {'key': 'D', 'text': 'Blame your previous employer completely.'},
        ],
        'answer': 'B'
    },
    {
        'prompt': 'When asked to give an example of leadership, you should:',
        'options': [
            {'key': 'A', 'text': 'Describe a time you coached or guided others.'},
            {'key': 'B', 'text': 'Talk only about managing tasks yourself.'},
            {'key': 'C', 'text': 'Say leadership is not part of your career.'},
            {'key': 'D', 'text': 'Give a theoretical definition only.'},
        ],
        'answer': 'A'
    },
    {
        'prompt': 'If you are asked a technical question you do not know, you should:',
        'options': [
            {'key': 'A', 'text': 'Make up an answer without admitting uncertainty.'},
            {'key': 'B', 'text': 'Explain your reasoning and what you would do next.'},
            {'key': 'C', 'text': 'Say you do not know and stop there.'},
            {'key': 'D', 'text': 'Ask to skip the question immediately.'},
        ],
        'answer': 'B'
    },
    {
        'prompt': 'Which answer is best when asked about your career goals?',
        'options': [
            {'key': 'A', 'text': 'Describe clear, realistic goals aligned with the company.'},
            {'key': 'B', 'text': 'Say your only goal is to get paid more.'},
            {'key': 'C', 'text': 'Give a generic answer about growth without detail.'},
            {'key': 'D', 'text': 'Say you have no long-term plans.'},
        ],
        'answer': 'A'
    },
    {
        'prompt': 'When discussing a failure, you should:',
        'options': [
            {'key': 'A', 'text': 'Blame others for the problem.'},
            {'key': 'B', 'text': 'Admit the mistake and share how you improved.'},
            {'key': 'C', 'text': 'Claim it never happened.'},
            {'key': 'D', 'text': 'Say failures are not relevant.'},
        ],
        'answer': 'B'
    },
    {
        'prompt': 'What is the best way to describe your communication style?',
        'options': [
            {'key': 'A', 'text': 'I prefer to avoid communication whenever possible.'},
            {'key': 'B', 'text': 'I tailor my communication to the audience and listen actively.'},
            {'key': 'C', 'text': 'I only communicate by email.'},
            {'key': 'D', 'text': 'I speak first and decide later.'},
        ],
        'answer': 'B'
    }
]

for item in HR_QUESTION_BANK:
    opt_dict = {o['key']: o['text'] for o in item['options']}
    AptitudeQuestion.objects.get_or_create(
        question_text=item['prompt'],
        defaults={
            'question_type': 'hr',
            'option_a': opt_dict['A'],
            'option_b': opt_dict['B'],
            'option_c': opt_dict['C'],
            'option_d': opt_dict['D'],
            'correct_answer': item['answer'],
            'difficulty': 'medium',
        }
    )
print("HR Questions seeded.")

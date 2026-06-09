import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'career_ai.settings')
django.setup()

from portal.models import AptitudeQuestion

# Logical Questions
AptitudeQuestion.objects.get_or_create(
    question_text="If all Bloops are Razzies and all Razzies are Lazzies, are all Bloops definitely Lazzies?",
    question_type="logical",
    option_a="Yes",
    option_b="No",
    option_c="Cannot be determined",
    option_d="Only on Tuesdays",
    correct_answer="A",
    difficulty="easy",
    explanation="By syllogism, if A is a subset of B, and B is a subset of C, then A is a subset of C."
)

AptitudeQuestion.objects.get_or_create(
    question_text="Which number comes next in the sequence: 2, 6, 12, 20, 30, ...?",
    question_type="logical",
    option_a="36",
    option_b="40",
    option_c="42",
    option_d="48",
    correct_answer="C",
    difficulty="medium",
    explanation="The differences between consecutive terms are 4, 6, 8, 10. The next difference is 12, so 30 + 12 = 42."
)

AptitudeQuestion.objects.get_or_create(
    question_text="Looking at a portrait of a man, Harsh said, 'His mother is the wife of my father\'s son. Brothers and sisters I have none.' At whose portrait was Harsh looking?",
    question_type="logical",
    option_a="His son",
    option_b="His cousin",
    option_c="His uncle",
    option_d="His nephew",
    correct_answer="A",
    difficulty="hard",
    explanation="Since Harsh has no siblings, 'my father's son' is Harsh himself. The portrait's mother is Harsh's wife. Therefore, the portrait is of Harsh's son."
)

# Verbal Questions
AptitudeQuestion.objects.get_or_create(
    question_text="Choose the synonym for 'EPHEMERAL':",
    question_type="verbal",
    option_a="Eternal",
    option_b="Transitory",
    option_c="Ethereal",
    option_d="Solid",
    correct_answer="B",
    difficulty="medium",
    explanation="Ephemeral means lasting for a very short time, which is synonymous with transitory."
)

AptitudeQuestion.objects.get_or_create(
    question_text="Select the correctly spelt word:",
    question_type="verbal",
    option_a="Accomodation",
    option_b="Acommodation",
    option_c="Accommodation",
    option_d="Acomodation",
    correct_answer="C",
    difficulty="easy",
    explanation="The correct spelling is 'Accommodation', with two 'c's and two 'm's."
)

AptitudeQuestion.objects.get_or_create(
    question_text="Find the antonym of 'MITIGATE':",
    question_type="verbal",
    option_a="Alleviate",
    option_b="Aggravate",
    option_c="Appease",
    option_d="Abate",
    correct_answer="B",
    difficulty="medium",
    explanation="Mitigate means to make less severe. The opposite is aggravate, which means to make worse."
)

print("Questions populated successfully!")
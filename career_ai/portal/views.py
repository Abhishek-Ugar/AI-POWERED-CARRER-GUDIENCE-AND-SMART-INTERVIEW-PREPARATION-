from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib.auth.models import User
from django.contrib import messages
from django.utils import timezone
from django.http import JsonResponse
from .career_model import predict_career, get_career_details
from .forms import CustomUserCreationForm, CustomAuthenticationForm, FeedbackForm, AptitudeQuestionForm
from .models import AptitudeQuestion, AptitudeTest, TestResponse, Feedback, MockInterview, InterviewResponse
import random
import json
from .ai_generator import generate_technical_questions

HR_QUESTION_BANK = [
    {
        'prompt': 'When asked about a weak area, which response is best?',
        'type': 'mcq',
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
        'type': 'mcq',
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
        'type': 'mcq',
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
        'type': 'mcq',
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
        'type': 'mcq',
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
        'type': 'mcq',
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
        'type': 'mcq',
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
        'type': 'mcq',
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
        'type': 'mcq',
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
        'type': 'mcq',
        'options': [
            {'key': 'A', 'text': 'I prefer to avoid communication whenever possible.'},
            {'key': 'B', 'text': 'I tailor my communication to the audience and listen actively.'},
            {'key': 'C', 'text': 'I only communicate by email.'},
            {'key': 'D', 'text': 'I speak first and decide later.'},
        ],
        'answer': 'B'
    }
]

TECHNICAL_QUESTION_BANK = {
    'Python': [
        {
            'prompt': 'What is the purpose of "self" in Python classes?',
            'type': 'mcq',
            'options': [
                {'key': 'A', 'text': 'It refers to the current instance of the class.'},
                {'key': 'B', 'text': 'It is a keyword to define a static method.'},
                {'key': 'C', 'text': 'It is used to import external modules.'},
                {'key': 'D', 'text': 'It is a reserved word for memory management.'},
            ],
            'answer': 'A'
        },
        {
            'prompt': 'Which of the following is an immutable data type in Python?',
            'type': 'mcq',
            'options': [
                {'key': 'A', 'text': 'List'},
                {'key': 'B', 'text': 'Dictionary'},
                {'key': 'C', 'text': 'Tuple'},
                {'key': 'D', 'text': 'Set'},
            ],
            'answer': 'C'
        },
        {
            'prompt': 'How do you handle exceptions in Python?',
            'type': 'mcq',
            'options': [
                {'key': 'A', 'text': 'using try-except blocks.'},
                {'key': 'B', 'text': 'using if-else statements.'},
                {'key': 'C', 'text': 'using catch-throw keywords.'},
                {'key': 'D', 'text': 'Python does not support exception handling.'},
            ],
            'answer': 'A'
        },
        {
            'prompt': 'What does the "range()" function return in Python 3?',
            'type': 'mcq',
            'options': [
                {'key': 'A', 'text': 'A list of integers.'},
                {'key': 'B', 'text': 'A generator-like range object.'},
                {'key': 'C', 'text': 'A tuple of numbers.'},
                {'key': 'D', 'text': 'An array of floats.'},
            ],
            'answer': 'B'
        }
    ],
    'Java': [
        {
            'prompt': 'Which keyword is used to inherit a class in Java?',
            'type': 'mcq',
            'options': [
                {'key': 'A', 'text': 'inherits'},
                {'key': 'B', 'text': 'implements'},
                {'key': 'C', 'text': 'extends'},
                {'key': 'D', 'text': 'import'},
            ],
            'answer': 'C'
        },
        {
            'prompt': 'What is the size of an "int" variable in Java?',
            'type': 'mcq',
            'options': [
                {'key': 'A', 'text': '8-bit'},
                {'key': 'B', 'text': '16-bit'},
                {'key': 'C', 'text': '32-bit'},
                {'key': 'D', 'text': '64-bit'},
            ],
            'answer': 'C'
        },
        {
            'prompt': 'Which of these is not a feature of Java?',
            'type': 'mcq',
            'options': [
                {'key': 'A', 'text': 'Object Oriented'},
                {'key': 'B', 'text': 'Platform Independent'},
                {'key': 'C', 'text': 'Pointers'},
                {'key': 'D', 'text': 'Robust'},
            ],
            'answer': 'C'
        }
    ],
    'JavaScript': [
        {
            'prompt': 'Which company developed JavaScript?',
            'type': 'mcq',
            'options': [
                {'key': 'A', 'text': 'Netscape'},
                {'key': 'B', 'text': 'Microsoft'},
                {'key': 'C', 'text': 'Google'},
                {'key': 'D', 'text': 'Oracle'},
            ],
            'answer': 'A'
        },
        {
            'prompt': 'How do you declare a constant in JavaScript?',
            'type': 'mcq',
            'options': [
                {'key': 'A', 'text': 'var'},
                {'key': 'B', 'text': 'let'},
                {'key': 'C', 'text': 'const'},
                {'key': 'D', 'text': 'constant'},
            ],
            'answer': 'C'
        }
    ],
    'SQL Database': [
        {
            'prompt': 'Which SQL statement is used to extract data from a database?',
            'type': 'mcq',
            'options': [
                {'key': 'A', 'text': 'GET'},
                {'key': 'B', 'text': 'OPEN'},
                {'key': 'C', 'text': 'SELECT'},
                {'key': 'D', 'text': 'EXTRACT'},
            ],
            'answer': 'C'
        },
        {
            'prompt': 'What does SQL stand for?',
            'type': 'mcq',
            'options': [
                {'key': 'A', 'text': 'Strong Query Language'},
                {'key': 'B', 'text': 'Structured Query Language'},
                {'key': 'C', 'text': 'Simple Query Language'},
                {'key': 'D', 'text': 'System Query Language'},
            ],
            'answer': 'B'
        }
    ]
}


def generate_interview_questions(count=20, interview_type='hr', skills=None):
    if interview_type == 'technical' and skills:
        return generate_technical_questions(skills, count)
    
    # HR or Fallback
    pool = HR_QUESTION_BANK.copy()
    random.shuffle(pool)
    selected = pool[:min(count, len(pool))]
    
    generated = []
    for index, question in enumerate(selected, start=1):
        generated.append({
            'id': index,
            'prompt': question['prompt'],
            'type': 'mcq',
            'options': question['options'],
            'answer': question['answer'],
        })
    return generated


def home(request):
    context = {}
    if request.user.is_authenticated:
        # Allow staff to see the student dashboard if they explicitly ask for it
        if request.user.is_staff and not request.GET.get('mode') == 'user':
            return redirect('admin_dashboard')
            
        # Get basic counts for stats at a glance
        apt_count = AptitudeTest.objects.filter(user=request.user, is_completed=True).count()
        int_count = MockInterview.objects.filter(user=request.user).count()
        total_count = apt_count + int_count
        
        # Simple average efficiency
        apt_scores = list(AptitudeTest.objects.filter(user=request.user, is_completed=True).values_list('score_percentage', flat=True))
        int_scores = list(MockInterview.objects.filter(user=request.user).values_list('score_percentage', flat=True))
        all_scores = apt_scores + int_scores
        
        avg_score = round(sum(all_scores) / len(all_scores)) if all_scores else 0
        
        context = {
            'total_score': avg_score,
            'total_count': total_count,
            'apt_count': apt_count,
            'int_count': int_count,
            'is_authenticated': True,
        }
    
    return render(request, 'home.html', context)

def register(request):
    """Handle user registration"""
    if request.user.is_authenticated:
        return redirect('home')
    
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            # Redirect to login page after successful registration
            messages.success(request, f'Account created successfully! Please log in with your credentials.')
            return redirect('login')
        else:
            # Add form errors as messages
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f'{field}: {error}')
    else:
        form = CustomUserCreationForm()
    
    return render(request, 'register.html', {'form': form})

def user_login(request):
    """Handle user login"""
    if request.user.is_authenticated:
        return redirect('home')
    
    if request.method == 'POST':
        form = CustomAuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                messages.success(request, f'Welcome back, {username}!')
                return redirect('home')
        else:
            messages.error(request, 'Invalid username or password.')
    else:
        form = CustomAuthenticationForm()
    
    return render(request, 'login.html', {'form': form})

def user_logout(request):
    """Handle user logout"""
    logout(request)
    messages.success(request, 'You have been logged out successfully.')
    return redirect('home')

@login_required(login_url='login')
def career_test(request):
    if request.method == 'POST':
        try:
            # Collect all skills from form
            skill_dict = {
                'python': int(request.POST.get('python', 0)),
                'java': int(request.POST.get('java', 0)),
                'javascript': int(request.POST.get('javascript', 0)),
                'sql_database': int(request.POST.get('sql_database', 0)),
                'math': int(request.POST.get('math', 0)),
                'statistics': int(request.POST.get('statistics', 0)),
                'communication': int(request.POST.get('communication', 0)),
                'problem_solving': int(request.POST.get('problem_solving', 0)),
                'machine_learning': int(request.POST.get('machine_learning', 0)),
                'web_design': int(request.POST.get('web_design', 0)),
                'leadership': int(request.POST.get('leadership', 0)),
                'analytical': int(request.POST.get('analytical', 0)),
            }
            
            # Validate all values are 0 or 1
            for skill, value in skill_dict.items():
                if value not in [0, 1]:
                    return render(request, 'career_test.html', {
                        'error': f'Please select Yes (1) or No (0) for {skill.replace("_", " ").title()}'
                    })
            
            # Get career prediction
            primary_career, confidence, matching_careers = predict_career(skill_dict)
            
            # Get career details
            career_details = get_career_details(primary_career)
            
            context = {
                'primary_career': primary_career,
                'confidence': round(confidence, 2),
                'matching_careers': matching_careers,
                'career_details': career_details,
                'selected_skills': skill_dict,
                'username': request.user.username,
            }
            
            return render(request, 'result.html', context)
        except ValueError:
            return render(request, 'career_test.html', {
                'error': 'Please select Yes (1) or No (0) for each skill'
            })
    skills = {
        'python': 'Python Development',
        'java': 'Java Development',
        'javascript': 'JavaScript / Web Tech',
        'sql_database': 'SQL & Database Management',
        'math': 'Mathematical Foundations',
        'statistics': 'Statistical Analysis',
        'machine_learning': 'Machine Learning / AI',
        'analytical': 'Analytical Thinking',
        'web_design': 'Web Design & UX',
        'problem_solving': 'Complex Problem Solving',
        'communication': 'Professional Communication',
        'leadership': 'Team Leadership',
    }

    return render(request, 'career_test.html', {'skills': skills})

@login_required(login_url='login')
def interview_setup(request):
    if request.method == 'POST':
        interview_type = request.POST.get('interview_type', 'hr')
        selected_skills = request.POST.getlist('skills')
        
        # Start the interview with these parameters
        questions = generate_interview_questions(20, interview_type, selected_skills)
        request.session['generated_interview_questions'] = questions
        request.session['interview_type'] = interview_type
        request.session['interview_skills'] = selected_skills
        
        return render(request, 'interview.html', {
            'questions': questions,
            'time_limit': 1200,
            'ai_generated': True,
            'interview_type': interview_type,
            'skills': selected_skills
        })

    return render(request, 'interview_setup.html')

@login_required(login_url='login')
def interview(request):
    if request.method == 'GET':
        return redirect('interview_setup')

    if request.method == 'POST':
        # Result processing logic
        questions_json = request.POST.get('generated_questions', '')
        questions = []
        if questions_json:
            try:
                questions = json.loads(questions_json)
            except json.JSONDecodeError:
                questions = request.session.get('generated_interview_questions', [])
        else:
            questions = request.session.get('generated_interview_questions', [])

        request.session.pop('generated_interview_questions', None)
        time_taken_str = request.POST.get('time_taken', '0')
        try:
            time_taken = int(time_taken_str)
        except ValueError:
            time_taken = 0

        results = []
        correct_count = 0
        for question in questions:
            selected_key = request.POST.get(f'answer_{question["id"]}', '').upper()
            selected_text = 'No answer selected'
            correct_text = ''
            for option in question['options']:
                if option['key'] == selected_key:
                    selected_text = option['text']
                if option['key'] == question['answer']:
                    correct_text = option['text']

            is_correct = selected_key == question['answer']
            if is_correct:
                correct_count += 1

            results.append({
                'prompt': question['prompt'],
                'selected_key': selected_key,
                'selected_text': selected_text,
                'correct_key': question['answer'],
                'correct_text': correct_text,
                'is_correct': is_correct,
            })

        # Save results to database
        interview_session = MockInterview.objects.create(
            user=request.user,
            interview_type=request.session.get('interview_type', 'hr'),
            skills=", ".join(request.session.get('interview_skills', [])),
            total_questions=len(questions),
            correct_answers=correct_count,
            score_percentage=(correct_count / len(questions) * 100) if questions else 0,
            time_taken=time_taken
        )

        for res in results:
            InterviewResponse.objects.create(
                interview=interview_session,
                prompt=res['prompt'],
                user_answer=res['selected_text'],
                correct_answer=res['correct_text'],
                is_correct=res['is_correct']
            )

        request.session.pop('interview_type', None)
        request.session.pop('interview_skills', None)

        minutes = time_taken // 60
        seconds = time_taken % 60

        score_pct = round((correct_count / len(questions) * 100), 1) if questions else 0.0

        # Determine performance tier
        if score_pct >= 80:
            performance_label = 'Excellent'
            performance_color = '#10b981'
            performance_bg = 'rgba(16,185,129,0.12)'
            performance_icon = 'star'
        elif score_pct >= 60:
            performance_label = 'Good'
            performance_color = '#f59e0b'
            performance_bg = 'rgba(245,158,11,0.12)'
            performance_icon = 'thumbs-up'
        elif score_pct >= 40:
            performance_label = 'Average'
            performance_color = '#6366f1'
            performance_bg = 'rgba(99,102,241,0.12)'
            performance_icon = 'minus-circle'
        else:
            performance_label = 'Needs Improvement'
            performance_color = '#ef4444'
            performance_bg = 'rgba(239,68,68,0.12)'
            performance_icon = 'trending-up'

        return render(request, 'interview_result.html', {
            'results': results,
            'correct_count': correct_count,
            'total_questions': len(questions),
            'wrong_count': len(questions) - correct_count,
            'score_percentage': score_pct,
            'time_minutes': minutes,
            'time_seconds': seconds,
            'performance_label': performance_label,
            'performance_color': performance_color,
            'performance_bg': performance_bg,
            'performance_icon': performance_icon,
        })


# --- Custom Admin Views ---

def admin_required(view_func):
    return user_passes_test(lambda u: u.is_staff, login_url='login')(view_func)

@admin_required
def admin_dashboard(request):
    """Overview of project statistics"""
    stats = {
        'total_users': User.objects.count(),
        'total_tests': AptitudeTest.objects.count(),
        'pending_feedback': Feedback.objects.filter(is_resolved=False).count(),
        'recent_tests': AptitudeTest.objects.filter(is_completed=True).order_by('-end_time')[:5],
        'recent_feedback': Feedback.objects.order_by('-created_at')[:5],
    }
    return render(request, 'admin/dashboard.html', {**stats, 'is_admin': True})

@admin_required
def admin_users(request):
    """Manage platform users"""
    users = User.objects.all().order_by('-date_joined')
    return render(request, 'admin/users.html', {'admin_users': users, 'is_admin': True})

@admin_required
def admin_feedback(request):
    """View and respond to user feedback"""
    feedbacks = Feedback.objects.all().order_by('-created_at')
    return render(request, 'admin/feedback.html', {'feedbacks': feedbacks, 'is_admin': True})

@admin_required
def admin_feedback_resolve(request, feedback_id):
    """Mark feedback as resolved with a response"""
    if request.method == 'POST':
        try:
            feedback = Feedback.objects.get(id=feedback_id)
            response_text = request.POST.get('response', '')
            feedback.response = response_text
            feedback.is_resolved = True
            feedback.save()
            messages.success(request, f'Feedback #{feedback_id} has been resolved.')
        except Feedback.DoesNotExist:
            messages.error(request, 'Feedback not found.')
    return redirect('admin_feedback')

@admin_required
def admin_questions(request):
    """Manage test questions"""
    q_type = request.GET.get('type')
    if q_type:
        questions = AptitudeQuestion.objects.filter(question_type=q_type).order_by('-id')
    else:
        questions = AptitudeQuestion.objects.all().order_by('-id')
    return render(request, 'admin/questions.html', {
        'questions': questions,
        'selected_type': q_type,
        'is_admin': True
    })


@admin_required
def admin_question_add(request):
    """Add a new aptitude question"""
    if request.method == 'POST':
        form = AptitudeQuestionForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Question added successfully.')
            return redirect('admin_questions')
    else:
        form = AptitudeQuestionForm()
    return render(request, 'admin/question_form.html', {'form': form, 'title': 'Add Question', 'is_admin': True})

@admin_required
def admin_question_edit(request, question_id):
    """Edit an existing aptitude question"""
    question = get_object_or_404(AptitudeQuestion, id=question_id)
    if request.method == 'POST':
        form = AptitudeQuestionForm(request.POST, instance=question)
        if form.is_valid():
            form.save()
            messages.success(request, 'Question updated successfully.')
            return redirect('admin_questions')
    else:
        form = AptitudeQuestionForm(instance=question)
    return render(request, 'admin/question_form.html', {'form': form, 'title': 'Edit Question', 'is_admin': True})

@admin_required
def admin_question_delete(request, question_id):
    """Delete an aptitude question"""
    if request.method == 'POST':
        question = get_object_or_404(AptitudeQuestion, id=question_id)
        question.delete()
        messages.success(request, 'Question deleted successfully.')
    return redirect('admin_questions')

@admin_required
def admin_user_toggle_staff(request, user_id):
    """Toggle staff status for a user"""
    if request.method == 'POST':
        u = get_object_or_404(User, id=user_id)
        if u == request.user:
            messages.error(request, "You cannot remove your own staff status.")
        else:
            u.is_staff = not u.is_staff
            u.save()
            messages.success(request, f"Updated status for {u.username}.")
    return redirect('admin_users')

@admin_required
def admin_user_delete(request, user_id):
    """Delete a user account"""
    if request.method == 'POST':
        u = get_object_or_404(User, id=user_id)
        if u.is_superuser:
            messages.error(request, "Superusers cannot be deleted via this panel.")
        else:
            u.delete()
            messages.success(request, "User deleted successfully.")
    return redirect('admin_users')

@login_required(login_url='login')
def aptitude_test_selection(request):
    """Display test type selection page"""
    return render(request, 'aptitude_test_selection.html')

@login_required(login_url='login')
def start_aptitude_test(request, test_type):
    """Start a specific aptitude test"""
    valid_types = ['aptitude', 'quantitative', 'reasoning', 'full']
    if test_type not in valid_types:
        messages.error(request, 'Invalid test type.')
        return redirect('aptitude_test_selection')

    # Clean up any incomplete tests of the same type for this user
    AptitudeTest.objects.filter(
        user=request.user,
        test_type=test_type,
        is_completed=False
    ).delete()

    # Always create a new test - don't resume existing ones to avoid question mismatch
    # Get questions based on test type
    if test_type == 'full':
        questions = list(AptitudeQuestion.objects.all().order_by('?')[:30])
    else:
        questions = list(AptitudeQuestion.objects.filter(question_type=test_type).order_by('?')[:10])

    if not questions:
        # Try without random ordering as fallback
        if test_type == 'full':
            questions = list(AptitudeQuestion.objects.all()[:30])
        else:
            questions = list(AptitudeQuestion.objects.filter(question_type=test_type)[:10])

        if not questions:
            messages.error(request, f'No questions available for {test_type} test. Please contact administrator.')
            return redirect('aptitude_test_selection')

    test = AptitudeTest.objects.create(
        user=request.user,
        test_type=test_type,
        total_questions=len(questions),
    )

    return render(request, 'aptitude_test.html', {
        'questions': questions,
        'test_type': test_type,
        'total_questions': len(questions),
        'time_limit': get_time_limit(test_type),
        'test_id': test.id,
    })

@login_required(login_url='login')
def submit_aptitude_test(request):
    """Submit aptitude test answers"""
    if request.method != 'POST':
        messages.error(request, 'Invalid request method.')
        return redirect('aptitude_test_selection')

    test_id = request.POST.get('test_id')
    answers_json = request.POST.get('answers', '{}')
    time_taken_str = request.POST.get('time_taken', '0')

    # Validate required fields
    if not test_id:
        messages.error(request, 'Test ID is missing.')
        return redirect('aptitude_test_selection')

    try:
        time_taken = int(time_taken_str)
    except ValueError:
        messages.error(request, 'Invalid time taken value.')
        return redirect('aptitude_test_selection')

    try:
        answers = json.loads(answers_json) if answers_json else {}
    except json.JSONDecodeError:
        messages.error(request, 'Invalid answers format.')
        return redirect('aptitude_test_selection')

    try:
        test = AptitudeTest.objects.get(id=test_id, user=request.user, is_completed=False)
    except AptitudeTest.DoesNotExist:
        messages.error(request, 'Test not found or already completed.')
        return redirect('aptitude_test_selection')

    # Process answers
    correct_count = 0
    for question_id, user_answer in answers.items():
        try:
            question = AptitudeQuestion.objects.get(id=question_id)
            is_correct = user_answer.upper() == question.correct_answer

            TestResponse.objects.create(
                test=test,
                question=question,
                user_answer=user_answer.upper(),
                is_correct=is_correct,
            )

            if is_correct:
                correct_count += 1
        except AptitudeQuestion.DoesNotExist:
            continue

    # Update test results
    test.correct_answers = correct_count
    test.score_percentage = (correct_count / test.total_questions) * 100 if test.total_questions > 0 else 0
    test.time_taken = time_taken
    test.end_time = timezone.now()
    test.is_completed = True
    test.save()

    messages.success(request, f'Test completed! Your score: {test.score_percentage:.1f}%')
    return redirect('aptitude_result', test_id=test.id)

@login_required(login_url='login')
def aptitude_result(request, test_id):
    """Display aptitude test results"""
    try:
        test = AptitudeTest.objects.get(id=test_id, user=request.user, is_completed=True)
        responses = TestResponse.objects.filter(test=test).select_related('question')

        job_suggestions = get_job_suggestions(test.test_type, test.score_percentage)

        minutes = test.time_taken // 60
        seconds = test.time_taken % 60

        # Historical performance data (score trend)
        history_tests = AptitudeTest.objects.filter(user=request.user, is_completed=True).order_by('end_time')
        history_data = [
            {
                'label': h.end_time.strftime('%d %b %Y'),
                'score': h.score_percentage,
                'test_type': h.test_type.title(),
            }
            for h in history_tests
        ]

        # Strength / weakness (section accuracy) for this test
        type_stats = {}
        for response in responses:
            qtype = response.question.question_type.title()
            type_stats.setdefault(qtype, {'correct': 0, 'total': 0})
            type_stats[qtype]['total'] += 1
            if response.is_correct:
                type_stats[qtype]['correct'] += 1

        section_accuracy = {
            qtype: round((stats['correct'] / stats['total']) * 100, 2)
            for qtype, stats in type_stats.items() if stats['total'] > 0
        }

        strengths = sorted(section_accuracy.items(), key=lambda i: i[1], reverse=True)
        weaknesses = sorted(section_accuracy.items(), key=lambda i: i[1])

        # Overall stats from all completed tests for user
        overall_type_stats = {}
        completed_responses = TestResponse.objects.filter(test__user=request.user, test__is_completed=True).select_related('question')
        for resp in completed_responses:
            qtype = resp.question.question_type.title()
            overall_type_stats.setdefault(qtype, {'correct': 0, 'total': 0})
            overall_type_stats[qtype]['total'] += 1
            if resp.is_correct:
                overall_type_stats[qtype]['correct'] += 1

        overall_section_accuracy = {
            qtype: round((stats['correct'] / stats['total']) * 100, 2)
            for qtype, stats in overall_type_stats.items() if stats['total'] > 0
        }

        overall_strengths = sorted(overall_section_accuracy.items(), key=lambda i: i[1], reverse=True)
        overall_weaknesses = sorted(overall_section_accuracy.items(), key=lambda i: i[1])

        context = {
            'test': test,
            'responses': responses,
            'job_suggestions': job_suggestions,
            'time_minutes': minutes,
            'time_seconds': seconds,
            'history_data_json': json.dumps(history_data),
            'section_accuracy_json': json.dumps(section_accuracy),
            'strengths': strengths,
            'weaknesses': weaknesses,
            'overall_section_accuracy': overall_section_accuracy,
            'overall_strengths': overall_strengths,
            'overall_weaknesses': overall_weaknesses,
        }

        return render(request, 'aptitude_result.html', context)
    except AptitudeTest.DoesNotExist:
        messages.error(request, 'Test result not found.')
        return redirect('aptitude_test_selection')


@login_required(login_url='login')
def submit_feedback(request):
    """Submit feedback from users"""
    if request.method == 'POST':
        form = FeedbackForm(request.POST)
        if form.is_valid():
            Feedback.objects.create(
                user=request.user,
                subject=form.cleaned_data['subject'],
                message=form.cleaned_data['message']
            )
            messages.success(request, 'Feedback submitted successfully. Thank you!')
            return redirect('aptitude_dashboard')
    else:
        form = FeedbackForm()

    return render(request, 'feedback_form.html', {'form': form})


@login_required(login_url='login')
def aptitude_dashboard(request):
    """Display saved test history for current user — includes both aptitude tests and mock interviews."""

    # ── Aptitude Tests ────────────────────────────────────────────────────────
    aptitude_qs = AptitudeTest.objects.filter(
        user=request.user, is_completed=True
    ).order_by('-end_time')

    sessions = []
    for t in aptitude_qs:
        minutes = t.time_taken // 60
        seconds = t.time_taken % 60
        sessions.append({
            'session_type': 'aptitude',
            'id': t.id,
            'label': t.test_type.replace('_', ' ').title(),
            'raw_type': t.test_type,
            'end_time': t.end_time,
            'score_percentage': round(t.score_percentage, 1),
            'correct_answers': t.correct_answers,
            'total_questions': t.total_questions,
            'time_minutes': minutes,
            'time_seconds': seconds,
        })

    # ── Mock Interviews ───────────────────────────────────────────────────────
    interview_qs = MockInterview.objects.filter(
        user=request.user
    ).order_by('-start_time')

    for mi in interview_qs:
        minutes = mi.time_taken // 60
        seconds = mi.time_taken % 60
        sessions.append({
            'session_type': 'interview',
            'id': mi.id,
            'label': mi.get_interview_type_display(),   # e.g. "HR & Behavioral" or "Technical"
            'raw_type': f"interview_{mi.interview_type}",
            'end_time': mi.start_time,
            'score_percentage': round(mi.score_percentage, 1),
            'correct_answers': mi.correct_answers,
            'total_questions': mi.total_questions,
            'time_minutes': minutes,
            'time_seconds': seconds,
        })

    # ── Merge & sort newest first ─────────────────────────────────────────────
    sessions.sort(key=lambda s: s['end_time'], reverse=True)

    # ── Aggregate stats ───────────────────────────────────────────────────────
    apt_count  = len(aptitude_qs)
    int_count  = interview_qs.count()

    all_scores = [s['score_percentage'] for s in sessions]
    avg_score  = round(sum(all_scores) / len(all_scores)) if all_scores else 0
    best_score = round(max(all_scores)) if all_scores else 0

    # Chart data (chronological order for line chart)
    chart_sessions = sorted(sessions, key=lambda s: s['end_time'])
    labels = [s['end_time'].strftime('%d %b') for s in chart_sessions]
    scores = [s['score_percentage'] for s in chart_sessions]

    return render(request, 'aptitude_dashboard.html', {
        'sessions': sessions,
        # keep legacy 'tests' alias so existing template refs still work
        'tests': sessions,
        'labels_json': json.dumps(labels),
        'scores_json': json.dumps(scores),
        'total_score': avg_score,
        'best_score': best_score,
        'apt_count': apt_count,
        'int_count': int_count,
        'total_sessions': len(sessions),
    })

def get_time_limit(test_type):
    """Get time limit for different test types (in minutes)"""
    limits = {
        'aptitude': 15,
        'quantitative': 20,
        'reasoning': 20,
        'full': 45,
    }
    return limits.get(test_type, 15)

def get_job_suggestions(test_type, score_percentage):
    """Generate job domain suggestions based on test performance"""
    suggestions = []

    if test_type == 'aptitude' or test_type == 'full':
        if score_percentage >= 80:
            suggestions.extend(['Software Engineer', 'Data Analyst', 'Financial Analyst'])
        elif score_percentage >= 60:
            suggestions.extend(['Business Analyst', 'Project Manager', 'Quality Assurance'])
        else:
            suggestions.extend(['Administrative Assistant', 'Customer Service', 'Operations'])

    if test_type == 'quantitative' or test_type == 'full':
        if score_percentage >= 80:
            suggestions.extend(['Data Scientist', 'Quantitative Analyst', 'Research Scientist'])
        elif score_percentage >= 60:
            suggestions.extend(['Financial Planner', 'Market Research Analyst', 'Statistician'])
        else:
            suggestions.extend(['Accountant', 'Bookkeeper', 'Sales Analyst'])

    if test_type == 'reasoning' or test_type == 'full':
        if score_percentage >= 80:
            suggestions.extend(['Management Consultant', 'Strategy Analyst', 'Legal Advisor'])
        elif score_percentage >= 60:
            suggestions.extend(['HR Manager', 'Training Coordinator', 'Compliance Officer'])
        else:
            suggestions.extend(['Administrative Support', 'Customer Relations', 'Operations Support'])

    # Remove duplicates and limit to top 5
    suggestions = list(set(suggestions))[:5]
    return suggestions
from django.db import models
from django.contrib.auth.models import User

class Student(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    skills = models.TextField()
    interest = models.CharField(max_length=100)

class CareerResult(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    predicted_career = models.CharField(max_length=100)
    score = models.FloatField()

class MockInterview(models.Model):
    INTERVIEW_TYPES = [
        ('hr', 'HR & Behavioral'),
        ('technical', 'Technical'),
    ]
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    interview_type = models.CharField(max_length=20, choices=INTERVIEW_TYPES)
    skills = models.TextField(blank=True) # JSON list or comma separated
    start_time = models.DateTimeField(auto_now_add=True)
    end_time = models.DateTimeField(auto_now=True)
    total_questions = models.IntegerField(default=0)
    correct_answers = models.IntegerField(default=0)
    score_percentage = models.FloatField(default=0.0)
    time_taken = models.IntegerField(default=0) # in seconds

    def __str__(self):
        return f"{self.user.username} - {self.get_interview_type_display()} ({self.score_percentage}%)"

class InterviewResponse(models.Model):
    interview = models.ForeignKey(MockInterview, on_delete=models.CASCADE, related_name='responses')
    prompt = models.TextField()
    user_answer = models.CharField(max_length=200)
    correct_answer = models.CharField(max_length=200)
    is_correct = models.BooleanField()

class Resume(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    file = models.FileField(upload_to="resumes/")
    analysis = models.TextField()

class Feedback(models.Model):
    user = models.ForeignKey('auth.User', null=True, blank=True, on_delete=models.SET_NULL)
    subject = models.CharField(max_length=150)
    message = models.TextField()
    is_resolved = models.BooleanField(default=False)
    response = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"[{self.created_at.strftime('%Y-%m-%d %H:%M')}] {self.subject} ({'Resolved' if self.is_resolved else 'Open'})"

class AptitudeQuestion(models.Model):
    QUESTION_TYPES = [
        ('logical', 'Logical'),
        ('quantitative', 'Quantitative'),
        ('verbal', 'Verbal'),
        ('hr', 'HR & Behavioral'),
        ('technical', 'Technical'),
        ('aptitude', 'Aptitude'),
        ('reasoning', 'Reasoning'),
    ]

    question_text = models.TextField()
    question_type = models.CharField(max_length=20, choices=QUESTION_TYPES)
    option_a = models.CharField(max_length=200)
    option_b = models.CharField(max_length=200)
    option_c = models.CharField(max_length=200)
    option_d = models.CharField(max_length=200)
    correct_answer = models.CharField(max_length=1, choices=[('A', 'A'), ('B', 'B'), ('C', 'C'), ('D', 'D')])
    difficulty = models.CharField(max_length=10, choices=[('easy', 'Easy'), ('medium', 'Medium'), ('hard', 'Hard')])
    explanation = models.TextField(blank=True)

    def __str__(self):
        return f"{self.question_type}: {self.question_text[:50]}..."

class AptitudeTest(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    test_type = models.CharField(max_length=20, choices=[
        ('aptitude', 'Aptitude Test'),
        ('quantitative', 'Quantitative Test'),
        ('reasoning', 'Reasoning Test'),
        ('full', 'Full Aptitude Test'),
    ])
    start_time = models.DateTimeField(auto_now_add=True)
    end_time = models.DateTimeField(null=True, blank=True)
    total_questions = models.IntegerField(default=0)
    correct_answers = models.IntegerField(default=0)
    score_percentage = models.FloatField(default=0.0)
    time_taken = models.IntegerField(default=0)  # in seconds
    is_completed = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.user.username} - {self.test_type} ({self.score_percentage}%)"

class TestResponse(models.Model):
    test = models.ForeignKey(AptitudeTest, on_delete=models.CASCADE)
    question = models.ForeignKey(AptitudeQuestion, on_delete=models.CASCADE)
    user_answer = models.CharField(max_length=1, choices=[('A', 'A'), ('B', 'B'), ('C', 'C'), ('D', 'D')])
    is_correct = models.BooleanField()
    time_taken = models.IntegerField(default=0)  # in seconds for this question
from django.contrib import admin
from .models import (
    Student, 
    CareerResult, 
    MockInterview, 
    InterviewResponse,
    Resume, 
    Feedback, 
    AptitudeQuestion, 
    AptitudeTest, 
    TestResponse
)

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'interest')
    search_fields = ('name', 'email')
    list_filter = ('interest',)

@admin.register(CareerResult)
class CareerResultAdmin(admin.ModelAdmin):
    list_display = ('student', 'predicted_career', 'score')
    search_fields = ('student__name', 'predicted_career')
    list_filter = ('predicted_career',)
    readonly_fields = ('score',)

@admin.register(Resume)
class ResumeAdmin(admin.ModelAdmin):
    list_display = ('student', 'file')
    search_fields = ('student__name',)

@admin.register(Feedback)
class FeedbackAdmin(admin.ModelAdmin):
    list_display = ('subject', 'user', 'is_resolved', 'created_at')
    list_filter = ('is_resolved', 'created_at')
    search_fields = ('subject', 'user__username', 'message')
    readonly_fields = ('created_at', 'updated_at')
    list_editable = ('is_resolved',)
    fieldsets = (
        ('Basic Information', {
            'fields': ('user', 'subject', 'message')
        }),
        ('Resolution Status', {
            'fields': ('is_resolved', 'response')
        }),
        ('Metadata', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )

@admin.register(AptitudeQuestion)
class AptitudeQuestionAdmin(admin.ModelAdmin):
    list_display = ('question_text_short', 'question_type', 'difficulty', 'correct_answer')
    list_filter = ('question_type', 'difficulty', 'correct_answer')
    search_fields = ('question_text', 'explanation')
    
    def question_text_short(self, obj):
        return obj.question_text[:100] + "..."
    question_text_short.short_description = 'Question'

@admin.register(AptitudeTest)
class AptitudeTestAdmin(admin.ModelAdmin):
    list_display = ('user', 'test_type', 'score_percentage', 'is_completed', 'end_time')
    list_filter = ('test_type', 'is_completed', 'end_time')
    search_fields = ('user__username', 'test_type')
    readonly_fields = ('start_time', 'end_time', 'score_percentage', 'time_taken')
    ordering = ('-end_time',)

@admin.register(TestResponse)
class TestResponseAdmin(admin.ModelAdmin):
    list_display = ('test', 'question_summary', 'user_answer', 'is_correct')
    list_filter = ('is_correct',)
    search_fields = ('test__user__username', 'question__question_text')
    readonly_fields = ('test', 'question', 'user_answer', 'is_correct', 'time_taken')

    def question_summary(self, obj):
        return str(obj.question)
    question_summary.short_description = 'Question Reference'

@admin.register(MockInterview)
class MockInterviewAdmin(admin.ModelAdmin):
    list_display = ('user', 'interview_type', 'score_percentage', 'end_time')
    list_filter = ('interview_type', 'end_time')
    search_fields = ('user__username', 'skills')
    readonly_fields = ('start_time', 'end_time', 'score_percentage', 'time_taken')

@admin.register(InterviewResponse)
class InterviewResponseAdmin(admin.ModelAdmin):
    list_display = ('interview', 'prompt_short', 'user_answer', 'is_correct')
    list_filter = ('is_correct',)
    
    def prompt_short(self, obj):
        return obj.prompt[:50] + "..."

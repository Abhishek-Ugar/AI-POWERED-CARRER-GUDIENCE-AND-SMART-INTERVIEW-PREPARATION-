from django.urls import path
from . import views
from django.contrib.auth import views as auth_views
from django.conf import settings

class CustomPasswordResetView(auth_views.PasswordResetView):
    template_name = 'password_reset.html'
    email_template_name = 'emails/password_reset_email.txt'
    html_email_template_name = 'emails/password_reset_email.html'
    subject_template_name = 'emails/password_reset_subject.txt'
    from_email = settings.DEFAULT_FROM_EMAIL
    domain_override = settings.SITE_DOMAIN

urlpatterns = [
    path('', views.home, name='home'),
    path('register/', views.register, name='register'),
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),
    path('career/', views.career_test, name='career_test'),
    path('interview/', views.interview, name='interview'),
    path('interview/setup/', views.interview_setup, name='interview_setup'),
    path('aptitude/', views.aptitude_test_selection, name='aptitude_test_selection'),
    path('aptitude/dashboard/', views.aptitude_dashboard, name='aptitude_dashboard'),
    path('aptitude/submit/', views.submit_aptitude_test, name='submit_aptitude_test'),
    path('aptitude/result/<int:test_id>/', views.aptitude_result, name='aptitude_result'),
    path('aptitude/<str:test_type>/', views.start_aptitude_test, name='start_aptitude_test'),
    path('feedback/', views.submit_feedback, name='submit_feedback'),
    
    # Custom Admin URLs
    path('custom-admin/', views.admin_dashboard, name='admin_dashboard'),
    path('custom-admin/feedback/', views.admin_feedback, name='admin_feedback'),
    path('custom-admin/feedback/<int:feedback_id>/resolve/', views.admin_feedback_resolve, name='admin_feedback_resolve'),
    
    # Question Management
    path('custom-admin/questions/', views.admin_questions, name='admin_questions'),
    path('custom-admin/questions/add/', views.admin_question_add, name='admin_question_add'),
    path('custom-admin/questions/<int:question_id>/edit/', views.admin_question_edit, name='admin_question_edit'),
    path('custom-admin/questions/<int:question_id>/delete/', views.admin_question_delete, name='admin_question_delete'),
    
    # User Management
    path('custom-admin/users/', views.admin_users, name='admin_users'),
    path('custom-admin/users/<int:user_id>/toggle-staff/', views.admin_user_toggle_staff, name='admin_user_toggle_staff'),
    path('custom-admin/users/<int:user_id>/delete/', views.admin_user_delete, name='admin_user_delete'),
    
    # Password Reset URLs
    path(
        'password_reset/',
        CustomPasswordResetView.as_view(),
        name='password_reset'
    ),
    path('password_reset/done/', auth_views.PasswordResetDoneView.as_view(template_name='password_reset_done.html'), name='password_reset_done'),
    path('reset/<uidb64>/<token>/', auth_views.PasswordResetConfirmView.as_view(template_name='password_reset_confirm.html'), name='password_reset_confirm'),
    path('reset/done/', auth_views.PasswordResetCompleteView.as_view(template_name='password_reset_complete.html'), name='password_reset_complete'),
]
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import numpy as np

# Comprehensive training data with multiple skills
data = {
    'python': [1, 1, 0, 0, 1, 0, 1, 0, 1, 1, 0, 1],
    'java': [0, 1, 0, 1, 0, 0, 1, 1, 0, 0, 0, 1],
    'javascript': [0, 1, 1, 0, 0, 0, 1, 0, 1, 0, 1, 0],
    'sql_database': [1, 0, 1, 1, 1, 0, 0, 1, 0, 1, 0, 0],
    'math': [1, 0, 1, 0, 1, 0, 1, 1, 0, 1, 0, 0],
    'statistics': [1, 0, 1, 0, 1, 0, 0, 1, 0, 1, 0, 0],
    'communication': [0, 1, 0, 1, 0, 1, 1, 0, 1, 0, 1, 1],
    'problem_solving': [1, 1, 1, 0, 1, 0, 1, 1, 1, 0, 0, 1],
    'machine_learning': [1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0],
    'web_design': [0, 1, 1, 0, 0, 0, 1, 0, 1, 0, 1, 0],
    'leadership': [0, 0, 0, 1, 0, 1, 0, 0, 0, 0, 1, 1],
    'analytical': [1, 0, 1, 1, 1, 0, 0, 1, 0, 1, 0, 0],
    'career': [
        'Data Scientist',
        'Full Stack Developer',
        'Data Analyst',
        'Project Manager',
        'AI Engineer',
        'HR Manager',
        'Full Stack Developer',
        'Database Administrator',
        'Machine Learning Engineer',
        'Business Analyst',
        'Marketing Manager',
        'Engineering Manager'
    ]
}

df = pd.DataFrame(data)

# Features for prediction
features = ['python', 'java', 'javascript', 'sql_database', 'math', 'statistics', 
            'communication', 'problem_solving', 'machine_learning', 'web_design', 
            'leadership', 'analytical']

X = df[features]
y = df['career']

# Train the model
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X, y)

# Career requirements mapping
career_requirements = {
    'Data Scientist': {
        'skills': ['Python', 'Math/Statistics', 'Machine Learning', 'SQL/Database'],
        'description': 'Analyze complex data and build predictive models'
    },
    'Full Stack Developer': {
        'skills': ['Python/Java', 'JavaScript', 'Web Design', 'Problem Solving'],
        'description': 'Develop both frontend and backend of web applications'
    },
    'Data Analyst': {
        'skills': ['SQL/Database', 'Statistics', 'Analytical Thinking', 'Communication'],
        'description': 'Extract insights from data to support business decisions'
    },
    'Project Manager': {
        'skills': ['Communication', 'Leadership', 'Problem Solving', 'Analytical'],
        'description': 'Lead teams and manage project timelines'
    },
    'AI Engineer': {
        'skills': ['Python', 'Machine Learning', 'Math/Statistics', 'Problem Solving'],
        'description': 'Develop artificial intelligence and automation solutions'
    },
    'HR Manager': {
        'skills': ['Communication', 'Leadership', 'Problem Solving', 'Analytical'],
        'description': 'Manage human resources and organizational development'
    },
    'Database Administrator': {
        'skills': ['SQL/Database', 'Problem Solving', 'Analytical Thinking'],
        'description': 'Maintain and optimize database systems'
    },
    'Machine Learning Engineer': {
        'skills': ['Python', 'Machine Learning', 'Math/Statistics', 'Problem Solving'],
        'description': 'Build and deploy machine learning models at scale'
    },
    'Business Analyst': {
        'skills': ['SQL/Database', 'Analytical Thinking', 'Communication', 'Problem Solving'],
        'description': 'Analyze business needs and recommend technology solutions'
    },
    'Engineering Manager': {
        'skills': ['Leadership', 'Communication', 'Problem Solving', 'Analytical'],
        'description': 'Manage engineering teams and technical projects'
    },
    'Marketing Manager': {
        'skills': ['Communication', 'Leadership', 'Analytical Thinking'],
        'description': 'Develop and execute marketing strategies'
    }
}

def predict_career(skill_dict):
    """
    Predict career based on skills dictionary
    
    Args:
        skill_dict: Dictionary with skill names as keys and 0/1 as values
        
    Returns:
        Tuple of (primary_career, confidence, matching_careers)
    """
    # Prepare input dataframe in correct feature order
    input_dict = {}
    for feature in features:
        input_dict[feature] = [skill_dict.get(feature, 0)]
    
    input_array = pd.DataFrame(input_dict)
    
    # Get prediction and probabilities
    career_pred = model.predict(input_array)[0]
    probabilities = model.predict_proba(input_array)[0]
    
    # Get confidence (highest probability)
    confidence = max(probabilities) * 100
    
    # Get top 3 matching careers
    class_indices = np.argsort(probabilities)[::-1][:3]
    matching_careers = [model.classes_[i] for i in class_indices]
    matching_scores = [probabilities[i] * 100 for i in class_indices]
    
    return career_pred, confidence, list(zip(matching_careers, matching_scores))

def get_career_details(career):
    """Get career details and requirements"""
    return career_requirements.get(career, {
        'skills': [],
        'description': 'Career details not available'
    })
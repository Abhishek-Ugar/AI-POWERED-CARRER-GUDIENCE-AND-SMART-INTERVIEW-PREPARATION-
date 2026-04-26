# CareerAI - Intelligent Career Guidance & Assessment Portal

![CareerAI Banner](https://via.placeholder.com/1200x400?text=CareerAI+-+Your+AI+Career+Partner)

**CareerAI** is an AI-powered, comprehensive career guidance and assessment platform designed to bridge the gap between academic education and professional career paths. The system leverages Machine Learning to analyze a student's skill set and suggest the most suitable career domains. Beyond prediction, the portal offers specialized modules for aptitude assessment, AI-driven mock interviews, and performance tracking.

---

## 🚀 Features

- **🧠 Career Path Prediction**: Uses a **Random Forest Classifier** to map a user's technical and soft skills to the best-fit professional roles.
- **📈 Aptitude & Psychometric Analysis**: Automated testing modules for quantitative and logical reasoning to prepare for screening processes.
- **🎤 AI Mock Interviews**: Simulate high-pressure interviews with specialized question banks (HR & Technical) and receive instant feedback.
- **📊 Analytics Dashboard**: Track your performance over time with visual data and insights.
- **📄 Resume Intelligence**: Smart parsing and analysis of resumes to highlight missing keywords and experience gaps.

---

## 💻 Tech Stack

### Frontend
- **HTML5 & CSS3** (Vanilla CSS with modern Flexbox/Grid, Glassmorphism design)
- **JavaScript (ES6)**
- **Chart.js** (for dynamic analytical reporting and data visualization)

### Backend
- **Python 3.10+**
- **Django 5.x** (MVT Architecture)
- **SQLite** (Development) / **PostgreSQL** (Production ready)

### Machine Learning
- **Scikit-learn** (Random Forest Classification model)
- **Pandas & NumPy** (Data processing)

---

## 🛠️ Installation & Setup

Follow these steps to get the project running locally:

### 1. Clone the repository
```bash
git clone https://github.com/your-username/career-ai.git
cd career-ai
```

### 2. Set up a Virtual Environment
```bash
python -m venv venv
```
Activate the virtual environment:
- **Windows**: `venv\Scripts\activate`
- **Mac/Linux**: `source venv/bin/activate`

### 3. Install Dependencies
```bash
cd career_ai
pip install -r requirements.txt
```
*(If `requirements.txt` is missing, ensure you install `django`, `scikit-learn`, `pandas`, `numpy`, and other necessary packages).*

### 4. Apply Database Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### 5. Create a Superuser (Admin)
```bash
python manage.py createsuperuser
```

### 6. Run the Development Server
```bash
python manage.py runserver
```
The application will be available at `http://127.0.0.1:8000/`.

---

## 📖 Usage

1. **Register/Login**: Create a student account or log in.
2. **Career Test**: Navigate to the "Career Path" section, input your skills (toggle Yes/No), and receive AI-driven career recommendations.
3. **Skill Assessment**: Take quantitative and logical reasoning tests to evaluate your aptitude.
4. **Mock Interviews**: Choose between HR and Technical interviews, select your skills, and practice with generated questions.
5. **Dashboard**: View your overall progress and scores on the home dashboard.

---

## 🏗️ System Architecture

The system follows a standard **Django MVT (Model-View-Template)** architecture.

- **Web Server**: Django handles routing and HTTP requests.
- **Business Logic Layer**: Manages user sessions, test logic, and interfaces with the ML engine.
- **Machine Learning Engine**: A decoupled Scikit-Learn Random Forest model that evaluates skill inputs and returns predictions with confidence scores.

---

## 🔮 Future Enhancements

- Integration of LLMs (like Gemini/GPT) for personalized resume reviews.
- Real-time generative speech analysis for mock interviews.
- Expanded dataset for more granular and diverse career predictions.

---

## 📄 License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.

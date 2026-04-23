# Project Synopsis: CareerAI - Intelligent Career Guidance & Assessment Portal

## Index

| Sl. No | Particulars | Page No |
| :--- | :--- | :--- |
| **1.** | **Synopsis** | **1** |
| 1.1 | Project Overview | 1 |
| 1.2 | Project Description | 1 |
| **2.** | **Introduction** | **3** |
| 2.1 | Brief Introduction | 3 |
| 2.2 | Objective and Scope | 4 |
| 2.3 | Theoretical Background & Problem Definition | 5 |
| 2.3.1 | Existing System | 5 |
| 2.3.2 | Proposed System | 6 |
| 2.3.3 | Advantages of Proposed System | 7 |
| **3.** | **System Analysis and Design** | **8** |
| **4.** | **Methodology Adopted** | **9** |
| **5.** | **System Planning [PERT chart]** | **10** |
| **6.** | **Requirement Elicitation and Analysis** | **11** |
| 6.1 | Feasibility Study | 11 |
| 6.2 | System Overview | 12 |
| 6.2.1 | Context Diagram | 12 |
| 6.3 | Requirement Elicitation | 13 |
| 6.3.1 | Use-case diagram | 13 |
| 6.3.2 | User Requirements and Software Requirements | 14 |
| **7.** | **System Implementation and Details of Hardware and Software** | **15** |
| 7.1 | Hardware Requirements | 15 |
| 7.2 | Software Requirements | 15 |
| 7.3 | Details of Software Used | 16 |
| 7.3.1 | Front-end | 16 |
| 7.3.2 | Back-end | 16 |
| 7.3.3 | Reporting | 16 |
| **8.** | **Design and Implementation** | **17** |
| 8.1 | High-Level Design | 17 |
| 8.2 | Low-Level Design | 18 |
| 8.3 | Database Design | 19 |
| 8.3.1 | ER Diagram | 19 |
| 8.3.2 | Class Diagram | 20 |
| 8.3.3 | Schema Diagram | 21 |
| 8.3.4 | Table Description | 22 |
| 8.4 | Input and Output Screens | 24 |
| 8.5 | Coding Examples | 25 |
| **9.** | **Testing** | **27** |
| 9.1 | Testing Methodology Used | 27 |
| 9.2 | Validation Process | 28 |
| 9.3 | Test Cases and Report | 29 |
| **10.** | **Conclusion, Limitations and Future Implementation** | **30** |
| **11.** | **Annexure** | **31** |
| 11.1 | Annexure – 1 : Acronyms and Abbreviations | 31 |
| 11.2 | Annexure – 2 : References | 32 |
| 11.2.1 | Bibliography | 32 |
| 11.2.2 | Websites | 32 |

---

## 1. Synopsis

### 1.1 Project Overview
**CareerAI** is an AI-powered, comprehensive career guidance and assessment platform designed to bridge the gap between academic education and professional career paths. The system leverages Machine Learning (Random Forest Classification) to analyze a student's skill set and suggest the most suitable career domains. Beyond prediction, the portal offers specialized modules for aptitude assessment, AI-driven mock interviews, and performance tracking via integrated analytics dashboards.

### 1.2 Project Description
The platform serves as a virtual career counselor. It implements a multi-layered assessment strategy:
1.  **Skill-to-Career Mapping**: A supervised ML model predicts career roles based on technical and soft skill inputs.
2.  **Psychometric & Aptitude Analysis**: Automated testing modules for quantitative and logical reasoning.
3.  **Interview Readiness**: An intelligent mock interview system with categorized question banks and instant feedback.
4.  **Data Visualization**: Comparative analysis of user performance over time using dynamic charts.

---

## 2. Introduction

### 2.1 Brief Introduction
In the contemporary competitive job market, choosing the right career path is a significant challenge for students. Conventional methods often rely on subjective advice. **CareerAI** introduces an objective, data-driven approach by integrating Artificial Intelligence into the career decision-making process.

### 2.2 Objective and Scope
**Objective**:
*   To design a system that predicts the best-fit career path for individuals.
*   To provide a structured environment for aptitude and interview preparation.
*   To visualize growth and identify areas of improvement through performance metrics.

**Scope**:
The scope includes student registration, automated skill assessment, career path prediction, aptitude testing (Quantitative/Reasoning), mock interview modules, and a comprehensive user dashboard.

### 2.3 Theoretical Background & Problem Definition

#### 2.3.1 Existing System
Most students currently seek career advice from academic counselors or online forums.
*   **Lack of Personalization**: Advice is generalized rather than data-driven.
*   **Manual Evaluation**: Career testing is often manual, slow, and prone to bias.
*   **Fragmented Tools**: Users have to use separate platforms for learning, testing, and interview practice.

#### 2.3.2 Proposed System
The proposed system, **CareerAI**, offers a unified portal that:
*   Uses **Random Forest Classifiers** for accurate career recommendations.
*   Provides **Real-time assessment** results and analytics.
*   Integrates **AI Mock Interviews** for professional readiness.

#### 2.3.3 Advantages of Proposed System
*   **Efficiency**: Instant career predictions and test evaluations.
*   **Accuracy**: ML models trained on industry-standard skill-to-role mappings.
*   **Engaging UI**: Modern, responsive interface with performance visualization.
*   **Scalability**: Easily extendable to include new career domains and advanced NLP-based interview feedback.

---

## 3. System Analysis and Design
The system follows the **Model-View-Template (MVT)** architecture of Django. System analysis was conducted via requirement gathering from industry trends. The design emphasizes modularity, ensuring that the AI prediction engine is decoupled from the user management and testing modules.

---

## 4. Methodology Adopted
The project follows an **Iterative Spiral Model**, allowing for continuous refinement of the ML model and front-end interface based on testing feedback.
1.  **Data Collection**: Mapping skills to 10+ professional roles.
2.  **Model Training**: Using Scikit-learn for supervised learning.
3.  **Web Integration**: Embedding the model into a Django backend.
4.  **UI/UX Design**: Creating a glassmorphic dashboard for better user engagement.

---

## 5. System Planning [PERT chart]

```mermaid
gantt
    title CareerAI Project Planning (PERT Chart Representation)
    dateFormat  YYYY-MM-DD
    section Phase 1: Initiation
    Requirement Gathering           :a1, 2026-04-01, 5d
    Feasibility Study               :after a1, 3d
    section Phase 2: Design
    System Architecture (HLD/LLD)   :2026-04-09, 5d
    Database Design (ER/Schema)     :2026-04-14, 3d
    section Phase 3: Development
    Backend Development (Django)    :2026-04-17, 10d
    ML Model Training (Random Forest):2026-04-17, 7d
    Frontend Integration (Dashboards):2026-04-24, 8d
    section Phase 4: Quality Assurance
    Unit & Integration Testing      :2026-05-02, 5d
    Final Deployment                :2026-05-07, 2d
```

---

## 6. Requirement Elicitation and Analysis

### 6.1 Feasibility Study
*   **Technical Feasibility**: Python and Django provide a robust ecosystem for ML integration.
*   **Economic Feasibility**: Open-source tools minimize infrastructure costs.
*   **Operational Feasibility**: The intuitive UI ensures minimal user training.

### 6.2 System Overview

#### 6.2.1 Context Diagram

```mermaid
graph LR
    User((User/Student)) -- Input Skills/Tests --> CareerAI[CareerAI System]
    Admin((System Admin)) -- Manage Questions/Data --> CareerAI
    CareerAI -- Career Prediction --> User
    CareerAI -- Performance Analytics --> User
    CareerAI -- Feedback Management --> Admin
```

### 6.3 Requirement Elicitation

#### 6.3.1 Use-case diagram

```mermaid
graph TD
    subgraph Users
        S[Student]
        A[Admin]
    end

    subgraph CareerAI_System
        UC1(Login / Register)
        UC2(Take Career Test)
        UC3(Attempt Aptitude Test)
        UC4(Practice Mock Interview)
        UC5(View Analytics Dashboard)
        UC6(Submit Feedback)
        UC7(Manage Question Bank)
        UC8(Generate Reports)
    end

    S --> UC1
    S --> UC2
    S --> UC3
    S --> UC4
    S --> UC5
    S --> UC6

    A --> UC1
    A --> UC7
    A --> UC8
```

---

## 7. System Implementation and Details of Hardware and Software

### 7.1 Hardware Requirements
*   **Processor**: Intel i5 or equivalent (Minimum).
*   **RAM**: 8GB (Recommended).
*   **Storage**: 500MB availability.
*   **Network**: Active internet for AI services (if using external API).

### 7.2 Software Requirements
*   **Operating System**: Windows / Linux / macOS.
*   **Language**: Python 3.10+.
*   **Framework**: Django 5.x.
*   **Environment**: Virtualenv.
*   **Database**: SQLite (Development) / PostgreSQL (Production).

### 7.3 Details of Software Used
#### 7.3.1 Front-end
*   Standard HTML5, CSS3 (Vanilla + Modern Flexbox/Grid).
*   JavaScript (ES6).
*   Chart.js for analytical reporting.

#### 7.3.2 Back-end
*   Django (Python-based high-level web framework).
*   Scikit-learn for the Machine Learning model.
*   Pandas & NumPy for data processing.

#### 7.3.3 Reporting
*   Integrated dashboard using Chart.js to render SVG/Canvas-based performance trends.

---

## 8. Design and Implementation

### 8.1 High-Level Design (HLD)

```mermaid
graph TD
    Client[Browser/Client Side] --> WebServer[Django Server]
    WebServer --> Auth[Authentication Layer]
    WebServer --> Logic[Business Logic Layer]
    Logic --> ML[Career Prediction Engine]
    Logic --> Test[Test Management Engine]
    ML --> Model[Random Forest Model]
    Test --> DB[(SQLite Database)]
```

### 8.2 Low-Level Design (LLD)

```mermaid
sequenceDiagram
    participant U as User
    participant V as View (Django)
    participant M as Career Model (ML)
    participant DB as Database

    U->>V: Request Career Prediction
    V->>U: Serve Skill Form
    U->>V: Submit Skill Scores
    V->>M: predict_career(skill_dict)
    M-->>V: Return Result + Confidence
    V->>DB: Save Result (CareerResult)
    V-->>U: Display Prediction Dashboard
```

### 8.3 Database Design

#### 8.3.1 ER Diagram

```mermaid
erDiagram
    USER ||--o{ APTITUDE_TEST : attempts
    USER ||--o{ FEEDBACK : submits
    APTITUDE_TEST ||--|{ TEST_RESPONSE : contains
    APTITUDE_QUESTION ||--o{ TEST_RESPONSE : answers
    STUDENT ||--|{ CAREER_RESULT : generated_for
```

#### 8.3.2 Class Diagram

```mermaid
classDiagram
    class User {
        +String username
        +String email
        +login()
        +logout()
    }
    class Student {
        +String name
        +String email
        +String skills
        +String interest
    }
    class AptitudeTest {
        +User user
        +String test_type
        +DateTime start_time
        +Float score_percentage
        +submit_test()
    }
    class AptitudeQuestion {
        +String question_text
        +String correct_answer
        +String difficulty
    }
    class CareerResult {
        +Student student
        +String predicted_career
        +Float score
    }
    User --|> Student : profile
    User "1" -- "*" AptitudeTest
    AptitudeTest "1" -- "*" TestResponse
    AptitudeQuestion "1" -- "*" TestResponse
```

#### 8.3.3 Schema Diagram

```mermaid
classDiagram
    class AUTH_USER {
        PK_id: Integer
        username: Varchar
        password: Hash
    }
    class PORTAL_STUDENT {
        PK_id: Integer
        name: Varchar
        email: Varchar
        skills: Text
    }
    class PORTAL_CAREERRESULT {
        PK_id: Integer
        FK_student_id: Integer
        predicted_career: Varchar
        score: Float
    }
    class PORTAL_APTITUDETEST {
        PK_id: Integer
        FK_user_id: Integer
        score_percentage: Float
        is_completed: Boolean
    }
```

#### 8.3.4 Table Description

| Table Name | Description | Key Fields |
| :--- | :--- | :--- |
| `Student` | Stores basic student profile data. | `name`, `email`, `skills` |
| `CareerResult` | Stores the outcome of the ML prediction. | `predicted_career`, `score` |
| `AptitudeQuestion` | Master bank for assessment questions. | `question_text`, `correct_answer` |
| `AptitudeTest` | Tracks individual test sessions for users. | `user`, `score_percentage`, `time_taken` |
| `TestResponse` | Stores user's choice for each question in a test. | `test_id`, `question_id`, `is_correct` |

### 8.4 Input and Output Screens
*   **Input**: User registration forms, Skill competency matrix (0-1 toggles), Aptitude MCQ interface.
*   **Output**: Career prediction cards, Performance line/bar charts, Detailed interview score reports.

### 8.5 Coding Examples

```python
# Career Prediction Logic (Scikit-Learn)
def predict_career(skill_dict):
    features = ['python', 'java', 'javascript', ...]
    input_array = [skill_dict.get(f, 0) for f in features]
    prediction = model.predict([input_array])[0]
    confidence = max(model.predict_proba([input_array])[0]) * 100
    return prediction, confidence
```

---

## 9. Testing

### 9.1 Testing Methodology Used
*   **Unit Testing**: Individual components like the `predict_career` function were tested for various skill combinations.
*   **Integration Testing**: Ensured the flow between the skill form, prediction engine, and database works seamlessly.
*   **System Testing**: Verified that the UI provides an intuitive experience across different viewports.

### 9.2 Validation Process
The validation process involved comparing the system's career predictions against a set of manually verified "ground truth" skill-role pairs to ensure the Random Forest model's accuracy.

### 9.3 Test Cases and Report
| Test Case ID | Scenario | Expected Result | Status |
| :--- | :--- | :--- | :--- |
| TC-01 | User Login with valid credentials | Successful redirection to Dashboard | PASS |
| TC-02 | Career Prediction with high ML skills | Predicted role should be 'AI Engineer' | PASS |
| TC-03 | Aptitude Test Timeout | Automatic submission of answers | PASS |
| TC-04 | Responsive Layout Check | Navigation adapts to mobile view | PASS |

---

## 10. Conclusion, Limitations and Future Implementation
**Conclusion**: **CareerAI** successfully provides a data-driven platform for career guidance, combining ML-based prediction with professional prep tools.
**Limitations**: The current model relies on an offline dataset. The AI interview module uses a question bank rather than real-time generative speech analysis.
**Future Implementation**: Integration of LLMs (Gemini/GPT) for personalized resume reviews and real-time audio-based interview feedback.

---

## 11. Annexure

### 11.1 Annexure – 1 : Acronyms and Abbreviations
*   **ML**: Machine Learning
*   **HLD**: High-Level Design
*   **LLD**: Low-Level Design
*   **ERD**: Entity-Relationship Diagram
*   **MVT**: Model-View-Template
*   **API**: Application Programming Interface

### 11.2 Annexure – 2 : References
#### 11.2.1 Bibliography
*   "Hands-On Machine Learning with Scikit-Learn" by Aurélien Géron.
*   "Django for Beginners" by William S. Vincent.

#### 11.2.2 Websites
*   Django Documentation: https://docs.djangoproject.com/
*   Scikit-learn Documentation: https://scikit-learn.org/
*   Mermaid.js Documentation: https://mermaid.js.org/

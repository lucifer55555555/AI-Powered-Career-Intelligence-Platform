# 🚀 CareerIntel AI: Unified Student Engagement Platform

An **AI-Powered Career Intelligence Platform** designed to help students make informed decisions using Predictive Analytics, NLP, and Explainable AI (XAI).

---

## 🌟 Key Features

### 🎯 1. Career Prediction (with XAI)
- **Model**: Random Forest Classifier (~89% Accuracy)
- **Explainable AI**: Provides reasoning for predictions based on input features (Math, Coding, Logical Reasoning, etc.).
- **Visuals**: Interactive probability charts using Plotly.

### 💡 2. Career Simulator (What-If Analysis)
- **Feature**: Simulate how improving specific skills impacts career prospects.
- **Decision Intelligence**: Dynamic "Current" vs "Improved" profile comparison with probability distribution.

### 📊 3. Skill Gap Analyzer
- Compares user-entered skills against industry-standard requirements for specific roles.
- Dynamic visualization of "Matching" vs "Missing" skills.

### 📄 3. Resume AI Analyzer (NLP)
- **Technology**: spaCy (NLP) & PyPDF2.
- Extracts key technical skills and entities from uploaded PDF resumes.
- Provides immediate feedback on profile strength.

### 💰 4. Loan Eligibility Predictor
- **Model**: Logistic Regression (~97% Accuracy).
- Estimates educational loan approval probability based on financial and academic data.
- Interactive Gauge charts for risk assessment.

### 🤖 5. AI Mentor Chatbot
- Context-aware student assistant for career guidance, internships, and educational queries.

### 📅 6. Personalized Learning Roadmap
- Generates a month-by-month step-by-step plan for 5 different career paths.

---

## 🛠️ Tech Stack

- **Frontend**: Streamlit
- **Machine Learning**: Scikit-learn, Pandas, NumPy
- **NLP**: spaCy, PyPDF2
- **Visualization**: Plotly
- **Backend**: Python

---

## 🏗️ System Architecture

```text
User Input (Scores, Skills, Resume)
          ↓
Streamlit UI (Frontend)
          ↓
Logic Layer (utils.py)
  ├── ML Models (Career, Loan)
  ├── NLP Engine (spaCy)
  └── XAI Engine (Explainability)
          ↓
Visual Output (Plotly, Roadmaps, Predictions)
```

---

## ⚙️ Setup & Installation

1. **Clone the repository**:
   ```bash
   git clone https://github.com/your-username/career-intel-ai.git
   cd career-intel-ai
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   python -m spacy download en_core_web_sm
   ```

3. **Train the models**:
   ```bash
   python create_datasets.py
   python train_career_model.py
   python train_loan_model.py
   ```

4. **Run the application**:
   ```bash
   streamlit run app.py
   ```

---

## 🎯 Project Impact
This project transforms a simple prediction tool into a comprehensive **Decision Support System**. By integrating Explainable AI and NLP-based resume analysis, it provides students with actionable insights rather than just binary outputs, making it a professional-grade portfolio project.

---
Built with ❤️ for Students.

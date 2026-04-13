import pandas as pd
import numpy as np
import os

def create_career_dataset():
    np.random.seed(42)
    n_samples = 1000
    
    # Features
    math_score = np.random.randint(40, 100, n_samples)
    coding_score = np.random.randint(40, 100, n_samples)
    communication_score = np.random.randint(40, 100, n_samples)
    design_score = np.random.randint(40, 100, n_samples)
    logical_score = np.random.randint(40, 100, n_samples)
    
    # Target: Career
    careers = []
    for i in range(n_samples):
        scores = {
            'Software Engineer': coding_score[i] * 0.5 + logical_score[i] * 0.3 + math_score[i] * 0.2,
            'Data Scientist': math_score[i] * 0.4 + coding_score[i] * 0.4 + logical_score[i] * 0.2,
            'UI/UX Designer': design_score[i] * 0.6 + communication_score[i] * 0.4,
            'Business Analyst': communication_score[i] * 0.5 + logical_score[i] * 0.5,
            'Technical Writer': communication_score[i] * 0.7 + coding_score[i] * 0.3
        }
        careers.append(max(scores, key=scores.get))
    
    df = pd.DataFrame({
        'math_score': math_score,
        'coding_score': coding_score,
        'communication_score': communication_score,
        'design_score': design_score,
        'logical_score': logical_score,
        'career': careers
    })
    
    os.makedirs('data', exist_ok=True)
    df.to_csv('data/career_data.csv', index=False)
    print("Career dataset created at data/career_data.csv")

def create_loan_dataset():
    np.random.seed(42)
    n_samples = 1000
    
    # Features
    income = np.random.randint(20000, 150000, n_samples)
    cgpa = np.random.uniform(5.0, 10.0, n_samples)
    loan_amount = np.random.randint(5000, 100000, n_samples)
    credit_score = np.random.randint(300, 850, n_samples)
    
    # Target: Loan Status (0: Denied, 1: Approved)
    status = []
    for i in range(n_samples):
        # Logic: higher income, higher cgpa, higher credit score increases approval chance
        score = (income[i] / 150000) * 0.4 + (cgpa[i] / 10.0) * 0.2 + (credit_score[i] / 850) * 0.4
        if score > 0.5 and loan_amount[i] < income[i] * 3:
            status.append(1)
        else:
            status.append(0)
            
    df = pd.DataFrame({
        'income': income,
        'cgpa': cgpa,
        'loan_amount': loan_amount,
        'credit_score': credit_score,
        'loan_status': status
    })
    
    df.to_csv('data/loan_data.csv', index=False)
    print("Loan dataset created at data/loan_data.csv")

if __name__ == "__main__":
    create_career_dataset()
    create_loan_dataset()

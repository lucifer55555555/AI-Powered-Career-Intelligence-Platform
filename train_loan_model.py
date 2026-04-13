import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
import joblib
import os

def train_loan_model():
    # Load dataset
    df = pd.read_csv('data/loan_data.csv')
    
    # Split into features and target
    X = df.drop('loan_status', axis=1)
    y = df['loan_status']
    
    # Split into train and test sets
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    # Initialize and train model
    model = LogisticRegression(max_iter=1000, random_state=42)
    model.fit(X_train, y_train)
    
    # Evaluate
    y_pred = model.predict(X_test)
    accuracy = accuracy_score(y_test, y_pred)
    print(f"Loan Eligibility Predictor Model Accuracy: {accuracy * 100:.2f}%")
    
    # Save model
    os.makedirs('models', exist_ok=True)
    joblib.dump(model, 'models/loan_model.pkl')
    print("Loan model saved to models/loan_model.pkl")

if __name__ == "__main__":
    train_loan_model()

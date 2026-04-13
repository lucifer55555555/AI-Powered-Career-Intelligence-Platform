import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
import joblib
import os

def train_career_model():
    # Load dataset
    df = pd.read_csv('data/career_data.csv')
    
    # Split into features and target
    X = df.drop('career', axis=1)
    y = df['career']
    
    # Split into train and test sets
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    # Initialize and train model
    model = RandomForestClassifier(n_estimators=100, random_state=42)
    model.fit(X_train, y_train)
    
    # Evaluate
    y_pred = model.predict(X_test)
    accuracy = accuracy_score(y_test, y_pred)
    print(f"Career Prediction Model Accuracy: {accuracy * 100:.2f}%")
    
    # Save model
    os.makedirs('models', exist_ok=True)
    joblib.dump(model, 'models/career_model.pkl')
    print("Career model saved to models/career_model.pkl")

if __name__ == "__main__":
    train_career_model()

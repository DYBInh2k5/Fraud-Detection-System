import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, confusion_matrix, roc_auc_score
from imblearn.over_sampling import SMOTE
import xgboost as xgb
import joblib
import matplotlib.pyplot as plt
import seaborn as sns

class FraudDetectionModel:
    def __init__(self):
        self.model = None
        self.scaler = StandardScaler()
        self.smote = SMOTE(random_state=42)
        
    def load_data(self, file_path):
        """Load và preprocess dữ liệu"""
        print("Loading data...")
        self.df = pd.read_csv(file_path)
        print(f"Dataset shape: {self.df.shape}")
        print(f"Fraud cases: {self.df['Class'].sum()}")
        print(f"Normal cases: {len(self.df) - self.df['Class'].sum()}")
        return self.df
    
    def preprocess_data(self):
        """Xử lý dữ liệu trước khi training"""
        print("Preprocessing data...")
        
        # Tách features và target
        X = self.df.drop('Class', axis=1)
        y = self.df['Class']
        
        # Chia train/test
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=0.2, random_state=42, stratify=y
        )
        
        # Scale features
        X_train_scaled = self.scaler.fit_transform(X_train)
        X_test_scaled = self.scaler.transform(X_test)
        
        # Áp dụng SMOTE để cân bằng dữ liệu
        print("Applying SMOTE...")
        X_train_balanced, y_train_balanced = self.smote.fit_resample(X_train_scaled, y_train)
        
        print(f"After SMOTE - Fraud: {sum(y_train_balanced)}, Normal: {len(y_train_balanced) - sum(y_train_balanced)}")
        
        return X_train_balanced, X_test_scaled, y_train_balanced, y_test
    
    def train_models(self, X_train, X_test, y_train, y_test):
        """Training nhiều models và so sánh"""
        models = {
            'Logistic Regression': LogisticRegression(random_state=42),
            'Random Forest': RandomForestClassifier(n_estimators=100, random_state=42),
            'XGBoost': xgb.XGBClassifier(random_state=42)
        }
        
        results = {}
        
        for name, model in models.items():
            print(f"\nTraining {name}...")
            model.fit(X_train, y_train)
            
            # Predictions
            y_pred = model.predict(X_test)
            y_pred_proba = model.predict_proba(X_test)[:, 1]
            
            # Metrics
            auc_score = roc_auc_score(y_test, y_pred_proba)
            
            results[name] = {
                'model': model,
                'auc_score': auc_score,
                'predictions': y_pred,
                'probabilities': y_pred_proba
            }
            
            print(f"AUC Score: {auc_score:.4f}")
            print("\nClassification Report:")
            print(classification_report(y_test, y_pred))
        
        # Chọn model tốt nhất
        best_model_name = max(results.keys(), key=lambda x: results[x]['auc_score'])
        self.model = results[best_model_name]['model']
        
        print(f"\nBest model: {best_model_name} (AUC: {results[best_model_name]['auc_score']:.4f})")
        
        return results, best_model_name
    
    def save_model(self, model_path="models/fraud_model.pkl", scaler_path="models/scaler.pkl"):
        """Lưu model và scaler"""
        import os
        os.makedirs("models", exist_ok=True)
        
        joblib.dump(self.model, model_path)
        joblib.dump(self.scaler, scaler_path)
        print(f"Model saved to {model_path}")
        print(f"Scaler saved to {scaler_path}")
    
    def plot_results(self, y_test, y_pred):
        """Vẽ confusion matrix và các biểu đồ"""
        plt.figure(figsize=(12, 4))
        
        # Confusion Matrix
        plt.subplot(1, 2, 1)
        cm = confusion_matrix(y_test, y_pred)
        sns.heatmap(cm, annot=True, fmt='d', cmap='Blues')
        plt.title('Confusion Matrix')
        plt.ylabel('Actual')
        plt.xlabel('Predicted')
        
        # Feature Importance (nếu có)
        if hasattr(self.model, 'feature_importances_'):
            plt.subplot(1, 2, 2)
            importances = self.model.feature_importances_
            indices = np.argsort(importances)[::-1][:10]
            plt.bar(range(10), importances[indices])
            plt.title('Top 10 Feature Importances')
            plt.xticks(range(10), [f'Feature_{i}' for i in indices], rotation=45)
        
        plt.tight_layout()
        plt.savefig('models/model_results.png')
        plt.show()

def main():
    # Khởi tạo model
    fraud_model = FraudDetectionModel()
    
    # Load data (thay đổi path theo dataset của bạn)
    # Download từ: https://www.kaggle.com/mlg-ulb/creditcardfraud
    data_path = "data/creditcard.csv"
    
    try:
        df = fraud_model.load_data(data_path)
    except FileNotFoundError:
        print(f"Dataset not found at {data_path}")
        print("Please download the Credit Card Fraud dataset from Kaggle")
        return
    
    # Preprocess
    X_train, X_test, y_train, y_test = fraud_model.preprocess_data()
    
    # Train models
    results, best_model = fraud_model.train_models(X_train, X_test, y_train, y_test)
    
    # Save model
    fraud_model.save_model()
    
    # Plot results
    best_predictions = results[best_model]['predictions']
    fraud_model.plot_results(y_test, best_predictions)
    
    print("\nTraining completed successfully!")

if __name__ == "__main__":
    main()
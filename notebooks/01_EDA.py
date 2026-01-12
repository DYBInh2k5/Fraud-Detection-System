"""
Exploratory Data Analysis (EDA) cho Credit Card Fraud Detection
Chạy file này để hiểu dữ liệu trước khi training model
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats
import warnings
warnings.filterwarnings('ignore')

def load_and_explore_data(file_path):
    """Load và khám phá dữ liệu cơ bản"""
    print("=== LOADING DATA ===")
    df = pd.read_csv(file_path)
    
    print(f"Dataset shape: {df.shape}")
    print(f"Memory usage: {df.memory_usage(deep=True).sum() / 1024**2:.2f} MB")
    
    print("\n=== BASIC INFO ===")
    print(df.info())
    
    print("\n=== MISSING VALUES ===")
    print(df.isnull().sum())
    
    print("\n=== TARGET DISTRIBUTION ===")
    fraud_count = df['Class'].value_counts()
    print(fraud_count)
    print(f"Fraud rate: {fraud_count[1] / len(df) * 100:.4f}%")
    
    return df

def analyze_fraud_distribution(df):
    """Phân tích phân phối gian lận"""
    print("\n=== FRAUD ANALYSIS ===")
    
    plt.figure(figsize=(15, 5))
    
    # Class distribution
    plt.subplot(1, 3, 1)
    df['Class'].value_counts().plot(kind='bar')
    plt.title('Class Distribution')
    plt.xlabel('Class (0: Normal, 1: Fraud)')
    plt.ylabel('Count')
    
    # Amount distribution
    plt.subplot(1, 3, 2)
    plt.hist(df[df['Class'] == 0]['Amount'], bins=50, alpha=0.7, label='Normal', density=True)
    plt.hist(df[df['Class'] == 1]['Amount'], bins=50, alpha=0.7, label='Fraud', density=True)
    plt.xlabel('Amount')
    plt.ylabel('Density')
    plt.legend()
    plt.title('Amount Distribution by Class')
    
    # Time distribution
    plt.subplot(1, 3, 3)
    plt.hist(df[df['Class'] == 0]['Time'], bins=50, alpha=0.7, label='Normal', density=True)
    plt.hist(df[df['Class'] == 1]['Time'], bins=50, alpha=0.7, label='Fraud', density=True)
    plt.xlabel('Time')
    plt.ylabel('Density')
    plt.legend()
    plt.title('Time Distribution by Class')
    
    plt.tight_layout()
    plt.savefig('notebooks/fraud_distribution.png')
    plt.show()

def analyze_correlations(df):
    """Phân tích correlation matrix"""
    print("\n=== CORRELATION ANALYSIS ===")
    
    # Tính correlation với target
    correlations = df.corr()['Class'].sort_values(ascending=False)
    print("Top 10 features correlated with fraud:")
    print(correlations.head(10))
    
    print("\nTop 10 features negatively correlated with fraud:")
    print(correlations.tail(10))
    
    # Vẽ heatmap cho top features
    top_features = correlations.abs().nlargest(15).index
    plt.figure(figsize=(12, 8))
    sns.heatmap(df[top_features].corr(), annot=True, cmap='coolwarm', center=0)
    plt.title('Correlation Matrix - Top Features')
    plt.tight_layout()
    plt.savefig('notebooks/correlation_matrix.png')
    plt.show()

def analyze_statistical_differences(df):
    """Phân tích sự khác biệt thống kê giữa fraud và normal"""
    print("\n=== STATISTICAL ANALYSIS ===")
    
    fraud_data = df[df['Class'] == 1]
    normal_data = df[df['Class'] == 0]
    
    # Chọn một số features quan trọng để phân tích
    features_to_analyze = ['Amount', 'Time'] + [col for col in df.columns if col.startswith('V')][:10]
    
    results = []
    
    for feature in features_to_analyze:
        # T-test
        t_stat, p_value = stats.ttest_ind(fraud_data[feature], normal_data[feature])
        
        # Descriptive statistics
        fraud_mean = fraud_data[feature].mean()
        normal_mean = normal_data[feature].mean()
        fraud_std = fraud_data[feature].std()
        normal_std = normal_data[feature].std()
        
        results.append({
            'Feature': feature,
            'Fraud_Mean': fraud_mean,
            'Normal_Mean': normal_mean,
            'Fraud_Std': fraud_std,
            'Normal_Std': normal_std,
            'T_Statistic': t_stat,
            'P_Value': p_value,
            'Significant': p_value < 0.05
        })
    
    results_df = pd.DataFrame(results)
    print(results_df.round(4))
    
    return results_df

def plot_feature_distributions(df):
    """Vẽ phân phối của các features quan trọng"""
    print("\n=== FEATURE DISTRIBUTIONS ===")
    
    # Chọn features có correlation cao với target
    correlations = df.corr()['Class'].abs().sort_values(ascending=False)
    top_features = correlations.head(9).index[1:]  # Bỏ 'Class' itself
    
    plt.figure(figsize=(15, 12))
    
    for i, feature in enumerate(top_features, 1):
        plt.subplot(3, 3, i)
        
        # Box plot
        df.boxplot(column=feature, by='Class', ax=plt.gca())
        plt.title(f'{feature} by Class')
        plt.suptitle('')  # Remove default title
    
    plt.tight_layout()
    plt.savefig('notebooks/feature_distributions.png')
    plt.show()

def generate_summary_report(df, results_df):
    """Tạo báo cáo tổng kết EDA"""
    print("\n" + "="*50)
    print("           EDA SUMMARY REPORT")
    print("="*50)
    
    print(f"Dataset Size: {df.shape[0]:,} transactions")
    print(f"Features: {df.shape[1]-1} (excluding target)")
    print(f"Fraud Cases: {df['Class'].sum():,} ({df['Class'].mean()*100:.4f}%)")
    print(f"Normal Cases: {len(df) - df['Class'].sum():,}")
    
    print(f"\nImbalance Ratio: 1:{(len(df) - df['Class'].sum()) // df['Class'].sum()}")
    
    print(f"\nAmount Statistics:")
    print(f"  Normal - Mean: ${df[df['Class']==0]['Amount'].mean():.2f}")
    print(f"  Fraud - Mean: ${df[df['Class']==1]['Amount'].mean():.2f}")
    
    significant_features = results_df[results_df['Significant']]['Feature'].tolist()
    print(f"\nStatistically Significant Features: {len(significant_features)}")
    print(f"Top 5: {significant_features[:5]}")
    
    print(f"\nRecommendations:")
    print("1. Use SMOTE or class weights due to severe imbalance")
    print("2. Focus on Precision and Recall metrics, not Accuracy")
    print("3. Consider ensemble methods (Random Forest, XGBoost)")
    print("4. Feature engineering on Amount and Time variables")
    print("5. Cross-validation with stratification")

def main():
    """Main EDA pipeline"""
    # Đường dẫn đến dataset
    data_path = "data/creditcard.csv"
    
    try:
        # Load và explore
        df = load_and_explore_data(data_path)
        
        # Các phân tích
        analyze_fraud_distribution(df)
        analyze_correlations(df)
        results_df = analyze_statistical_differences(df)
        plot_feature_distributions(df)
        
        # Báo cáo tổng kết
        generate_summary_report(df, results_df)
        
        print(f"\nEDA completed! Check 'notebooks/' folder for saved plots.")
        
    except FileNotFoundError:
        print(f"Dataset not found at {data_path}")
        print("Please download the Credit Card Fraud dataset from:")
        print("https://www.kaggle.com/mlg-ulb/creditcardfraud")
        print("And place it in the 'data/' folder")

if __name__ == "__main__":
    main()
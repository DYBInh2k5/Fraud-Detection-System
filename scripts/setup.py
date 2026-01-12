#!/usr/bin/env python3
"""
Setup script cho Fraud Detection System
Tự động tạo thư mục và download dataset nếu cần
"""

import os
import sys
import subprocess
import urllib.request
import zipfile
from pathlib import Path

def create_directories():
    """Tạo các thư mục cần thiết"""
    directories = [
        'data',
        'models',
        'notebooks/plots',
        'logs',
        'backend/tests',
        'frontend/public',
        'frontend/src/components'
    ]
    
    for directory in directories:
        Path(directory).mkdir(parents=True, exist_ok=True)
        print(f"✓ Created directory: {directory}")

def install_backend_dependencies():
    """Cài đặt dependencies cho backend"""
    print("\n📦 Installing backend dependencies...")
    try:
        subprocess.run([
            sys.executable, "-m", "pip", "install", "-r", "backend/requirements.txt"
        ], check=True)
        print("✓ Backend dependencies installed successfully")
    except subprocess.CalledProcessError:
        print("❌ Failed to install backend dependencies")
        return False
    return True

def install_frontend_dependencies():
    """Cài đặt dependencies cho frontend"""
    print("\n📦 Installing frontend dependencies...")
    try:
        subprocess.run(["npm", "install"], cwd="frontend", check=True)
        print("✓ Frontend dependencies installed successfully")
    except subprocess.CalledProcessError:
        print("❌ Failed to install frontend dependencies")
        print("Make sure Node.js and npm are installed")
        return False
    return True

def download_sample_dataset():
    """Download sample dataset nếu chưa có"""
    data_file = "data/creditcard.csv"
    
    if os.path.exists(data_file):
        print(f"✓ Dataset already exists at {data_file}")
        return True
    
    print("\n📊 Dataset not found. Please download manually:")
    print("1. Go to: https://www.kaggle.com/mlg-ulb/creditcardfraud")
    print("2. Download creditcard.csv")
    print("3. Place it in the 'data/' folder")
    print("\nAlternatively, you can use any CSV with similar structure:")
    print("- Columns V1-V28 (PCA features)")
    print("- Amount column")
    print("- Time column") 
    print("- Class column (0=Normal, 1=Fraud)")
    
    return False

def create_sample_data():
    """Tạo sample data để test hệ thống"""
    import pandas as pd
    import numpy as np
    
    print("\n🔧 Creating sample data for testing...")
    
    # Tạo sample data nhỏ để test
    np.random.seed(42)
    n_samples = 1000
    
    # Tạo features giả
    data = {
        'Time': np.random.randint(0, 172800, n_samples),  # 2 days in seconds
        'Amount': np.random.exponential(100, n_samples),
    }
    
    # Tạo V1-V28 features (PCA components)
    for i in range(1, 29):
        data[f'V{i}'] = np.random.normal(0, 1, n_samples)
    
    # Tạo target với imbalance
    fraud_indices = np.random.choice(n_samples, size=int(n_samples * 0.002), replace=False)
    data['Class'] = np.zeros(n_samples)
    data['Class'][fraud_indices] = 1
    
    # Làm cho fraud cases có pattern khác biệt
    for idx in fraud_indices:
        data['Amount'][idx] *= np.random.uniform(0.1, 5.0)  # Unusual amounts
        for i in range(1, 6):  # Modify some V features
            data[f'V{i}'][idx] *= np.random.uniform(2, 5)
    
    df = pd.DataFrame(data)
    df.to_csv('data/sample_creditcard.csv', index=False)
    
    print("✓ Sample dataset created at data/sample_creditcard.csv")
    print(f"  - Total samples: {len(df)}")
    print(f"  - Fraud cases: {df['Class'].sum()}")
    print(f"  - Normal cases: {len(df) - df['Class'].sum()}")
    
    return True

def create_config_files():
    """Tạo các file config cần thiết"""
    
    # .env file cho backend
    env_content = """
# Backend Configuration
DEBUG=True
API_HOST=0.0.0.0
API_PORT=8000

# Model Configuration
MODEL_PATH=models/fraud_model.pkl
SCALER_PATH=models/scaler.pkl

# Database (if using)
DATABASE_URL=sqlite:///./fraud_detection.db
"""
    
    with open('backend/.env', 'w') as f:
        f.write(env_content.strip())
    
    # .gitignore
    gitignore_content = """
# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
env/
venv/
ENV/
env.bak/
venv.bak/

# Data files
data/*.csv
data/*.json
!data/sample_*.csv

# Models
models/*.pkl
models/*.joblib
models/*.h5

# Logs
logs/*.log

# Node modules
frontend/node_modules/
frontend/build/

# IDE
.vscode/
.idea/
*.swp
*.swo

# OS
.DS_Store
Thumbs.db

# Environment
.env
.env.local
.env.development.local
.env.test.local
.env.production.local
"""
    
    with open('.gitignore', 'w') as f:
        f.write(gitignore_content.strip())
    
    print("✓ Configuration files created")

def main():
    """Main setup function"""
    print("🚀 Setting up Fraud Detection System...")
    print("=" * 50)
    
    # Tạo thư mục
    create_directories()
    
    # Tạo config files
    create_config_files()
    
    # Cài đặt dependencies
    backend_ok = install_backend_dependencies()
    frontend_ok = install_frontend_dependencies()
    
    # Xử lý dataset
    if not download_sample_dataset():
        create_sample_data()
    
    print("\n" + "=" * 50)
    print("🎉 Setup completed!")
    
    if backend_ok and frontend_ok:
        print("\n📋 Next steps:")
        print("1. Run EDA: python notebooks/01_EDA.py")
        print("2. Train model: python models/train_model.py")
        print("3. Start backend: cd backend && python main.py")
        print("4. Start frontend: cd frontend && npm start")
        print("5. Or use Docker: docker-compose up")
    else:
        print("\n⚠️  Some dependencies failed to install.")
        print("Please check the error messages above and install manually.")
    
    print("\n📚 Documentation:")
    print("- Backend API: http://localhost:8000/docs")
    print("- Frontend: http://localhost:3000")
    print("- Project structure: See README.md")

if __name__ == "__main__":
    main()
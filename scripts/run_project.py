#!/usr/bin/env python3
"""
Script để chạy toàn bộ pipeline của dự án Fraud Detection
"""

import subprocess
import sys
import os
import time
from pathlib import Path

def run_eda():
    """Chạy Exploratory Data Analysis"""
    print("🔍 Running Exploratory Data Analysis...")
    try:
        result = subprocess.run([
            sys.executable, "notebooks/01_EDA.py"
        ], capture_output=True, text=True)
        
        if result.returncode == 0:
            print("✓ EDA completed successfully")
            return True
        else:
            print("❌ EDA failed:")
            print(result.stderr)
            return False
    except Exception as e:
        print(f"❌ Error running EDA: {e}")
        return False

def train_model():
    """Train machine learning model"""
    print("\n🤖 Training Machine Learning Model...")
    try:
        result = subprocess.run([
            sys.executable, "models/train_model.py"
        ], capture_output=True, text=True)
        
        if result.returncode == 0:
            print("✓ Model training completed successfully")
            return True
        else:
            print("❌ Model training failed:")
            print(result.stderr)
            return False
    except Exception as e:
        print(f"❌ Error training model: {e}")
        return False

def check_model_exists():
    """Kiểm tra xem model đã được train chưa"""
    model_path = Path("models/fraud_model.pkl")
    scaler_path = Path("models/scaler.pkl")
    
    return model_path.exists() and scaler_path.exists()

def start_backend():
    """Khởi động backend server"""
    print("\n🖥️  Starting Backend Server...")
    try:
        # Chạy backend trong background
        process = subprocess.Popen([
            sys.executable, "-m", "uvicorn", "main:app", 
            "--host", "0.0.0.0", "--port", "8000", "--reload"
        ], cwd="backend")
        
        print("✓ Backend server started at http://localhost:8000")
        print("  - API Documentation: http://localhost:8000/docs")
        return process
    except Exception as e:
        print(f"❌ Error starting backend: {e}")
        return None

def start_frontend():
    """Khởi động frontend development server"""
    print("\n🌐 Starting Frontend Server...")
    try:
        # Kiểm tra xem node_modules có tồn tại không
        if not Path("frontend/node_modules").exists():
            print("📦 Installing frontend dependencies...")
            subprocess.run(["npm", "install"], cwd="frontend", check=True)
        
        # Chạy frontend trong background
        process = subprocess.Popen([
            "npm", "start"
        ], cwd="frontend")
        
        print("✓ Frontend server started at http://localhost:3000")
        return process
    except Exception as e:
        print(f"❌ Error starting frontend: {e}")
        return None

def run_tests():
    """Chạy tests cơ bản"""
    print("\n🧪 Running Basic Tests...")
    
    # Test API endpoint
    try:
        import requests
        import time
        
        # Đợi backend khởi động
        time.sleep(3)
        
        # Test health endpoint
        response = requests.get("http://localhost:8000/", timeout=5)
        if response.status_code == 200:
            print("✓ Backend health check passed")
        else:
            print("❌ Backend health check failed")
            
        # Test statistics endpoint
        response = requests.get("http://localhost:8000/statistics", timeout=5)
        if response.status_code == 200:
            print("✓ Statistics endpoint working")
        else:
            print("❌ Statistics endpoint failed")
            
    except Exception as e:
        print(f"⚠️  API tests failed: {e}")
        print("This is normal if backend is still starting up")

def main():
    """Main function để chạy toàn bộ project"""
    print("🚀 Starting Fraud Detection System Pipeline")
    print("=" * 60)
    
    # Kiểm tra dataset
    if not Path("data").exists() or not any(Path("data").glob("*.csv")):
        print("❌ No dataset found in data/ folder")
        print("Please run setup.py first or download the dataset")
        return
    
    # Chạy EDA nếu chưa có plots
    if not Path("notebooks/fraud_distribution.png").exists():
        if not run_eda():
            print("⚠️  EDA failed, but continuing...")
    
    # Train model nếu chưa có
    if not check_model_exists():
        print("🔧 Model not found, training new model...")
        if not train_model():
            print("❌ Cannot continue without trained model")
            return
    else:
        print("✓ Trained model found")
    
    # Khởi động servers
    backend_process = start_backend()
    if backend_process is None:
        print("❌ Cannot start backend server")
        return
    
    # Đợi backend khởi động
    time.sleep(2)
    
    frontend_process = start_frontend()
    if frontend_process is None:
        print("❌ Cannot start frontend server")
        backend_process.terminate()
        return
    
    # Chạy tests cơ bản
    run_tests()
    
    print("\n" + "=" * 60)
    print("🎉 Fraud Detection System is running!")
    print("\n📊 Access Points:")
    print("- Frontend Dashboard: http://localhost:3000")
    print("- Backend API: http://localhost:8000")
    print("- API Documentation: http://localhost:8000/docs")
    
    print("\n🔧 Development Commands:")
    print("- View logs: Check terminal output")
    print("- Stop servers: Press Ctrl+C")
    print("- Restart: Run this script again")
    
    try:
        print("\n⌨️  Press Ctrl+C to stop all servers...")
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("\n🛑 Stopping servers...")
        if backend_process:
            backend_process.terminate()
        if frontend_process:
            frontend_process.terminate()
        print("✓ All servers stopped")

if __name__ == "__main__":
    main()
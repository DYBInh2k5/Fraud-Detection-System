#!/usr/bin/env python3
"""
Demo script cho Fraud Detection System
Chạy các test API và hiển thị kết quả
"""

import requests
import json
import time

def test_api():
    """Test các API endpoints"""
    base_url = "http://localhost:8080"
    
    print("🚀 Testing Fraud Detection API")
    print("=" * 50)
    
    # Test health endpoint
    try:
        response = requests.get(f"{base_url}/")
        if response.status_code == 200:
            print("✅ Health Check: API is running!")
            print(f"   Response: {response.json()['message']}")
        else:
            print("❌ Health Check failed")
            return False
    except Exception as e:
        print(f"❌ Cannot connect to API: {e}")
        return False
    
    print()
    
    # Test statistics endpoint
    try:
        response = requests.get(f"{base_url}/statistics")
        if response.status_code == 200:
            stats = response.json()
            print("📊 Statistics:")
            print(f"   Total Transactions: {stats['total_transactions']:,}")
            print(f"   Fraud Detected: {stats['fraud_detected']:,}")
            print(f"   Fraud Rate: {stats['fraud_rate']}%")
            print(f"   Model Accuracy: {stats['accuracy']}%")
            print(f"   Precision: {stats['precision']}%")
            print(f"   Recall: {stats['recall']}%")
            print(f"   F1-Score: {stats['f1_score']}%")
        else:
            print("❌ Statistics endpoint failed")
    except Exception as e:
        print(f"❌ Statistics error: {e}")
    
    print()
    
    # Test prediction endpoint với các cases khác nhau
    test_cases = [
        {"name": "Normal Transaction", "amount": 50.0, "time": 1200},
        {"name": "Suspicious Transaction", "amount": 500.0, "time": 3600},
        {"name": "High Risk Transaction", "amount": 2000.0, "time": 7200},
        {"name": "Very Small Transaction", "amount": 1.0, "time": 900},
        {"name": "Large Transaction", "amount": 5000.0, "time": 10800},
    ]
    
    print("🔍 Testing Fraud Predictions:")
    print("-" * 50)
    
    for case in test_cases:
        try:
            payload = {
                "amount": case["amount"],
                "time": case["time"],
                "v1": 0.0,
                "v2": 0.0,
                "v3": 0.0,
                "v4": 0.0,
                "v5": 0.0
            }
            
            response = requests.post(
                f"{base_url}/predict",
                json=payload,
                headers={"Content-Type": "application/json"}
            )
            
            if response.status_code == 200:
                result = response.json()
                fraud_status = "🚨 FRAUD" if result["is_fraud"] else "✅ NORMAL"
                probability = result["fraud_probability"] * 100
                risk_level = result["risk_level"]
                
                print(f"{case['name']}:")
                print(f"   Amount: ${case['amount']:.2f}")
                print(f"   Result: {fraud_status}")
                print(f"   Probability: {probability:.1f}%")
                print(f"   Risk Level: {risk_level}")
                print()
            else:
                print(f"❌ Prediction failed for {case['name']}")
                
        except Exception as e:
            print(f"❌ Error testing {case['name']}: {e}")
    
    return True

def show_api_docs():
    """Hiển thị thông tin về API"""
    print("\n" + "=" * 50)
    print("📚 API Documentation")
    print("=" * 50)
    print("Backend API: http://localhost:8080")
    print("Interactive Docs: http://localhost:8080/docs")
    print()
    print("Available Endpoints:")
    print("  GET  /                 - Health check")
    print("  GET  /statistics       - Model performance stats")
    print("  POST /predict          - Fraud prediction")
    print()
    print("Prediction Request Format:")
    print(json.dumps({
        "amount": 150.50,
        "time": 3600,
        "v1": 0.0,
        "v2": 0.0,
        "v3": 0.0,
        "v4": 0.0,
        "v5": 0.0
    }, indent=2))

def main():
    """Main demo function"""
    print("🎯 Fraud Detection System Demo")
    print("=" * 60)
    
    # Test API
    if test_api():
        show_api_docs()
        
        print("\n" + "=" * 60)
        print("🎉 Demo completed successfully!")
        print("\n💡 Next Steps:")
        print("1. Open browser: http://localhost:8080/docs (API Documentation)")
        print("2. Try different transaction amounts in the prediction endpoint")
        print("3. Check the model logic in backend/main.py")
        print("4. Extend with real ML model training")
        
    else:
        print("\n❌ Demo failed. Make sure backend is running:")
        print("   cd fraud-detection-system/backend")
        print("   python main.py")

if __name__ == "__main__":
    main()
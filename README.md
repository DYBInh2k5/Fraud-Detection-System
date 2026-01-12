# Fraud Detection System

🚀 **Hệ thống phát hiện gian lận tài chính sử dụng Machine Learning**

## 📋 Mô tả dự án

Đây là một hệ thống phát hiện gian lận hoàn chỉnh được xây dựng cho đồ án tốt nghiệp, bao gồm:
- Backend API với FastAPI
- Frontend Dashboard với React + Ant Design  
- Machine Learning models để phát hiện gian lận
- Docker support cho deployment

## 🏗️ Kiến trúc hệ thống

```
fraud-detection-system/
├── backend/                 # FastAPI backend
│   ├── main.py             # API endpoints
│   └── requirements.txt    # Python dependencies
├── frontend/               # React dashboard
│   ├── src/
│   │   ├── App.js         # Main React component
│   │   └── App.css        # Styling
│   └── package.json       # Node dependencies
├── models/                 # ML models và training scripts
│   └── train_model.py     # Model training pipeline
├── data/                   # Dataset
├── notebooks/              # Jupyter notebooks cho EDA
├── docker/                 # Docker configuration
└── scripts/                # Setup và automation scripts
```

## ✨ Tính năng chính

### 🔥 Backend API
- ✅ **Real-time fraud prediction** với REST API
- ✅ **Model performance statistics** 
- ✅ **Health check endpoints**
- ✅ **Interactive API documentation** (Swagger/OpenAPI)

### 🎨 Frontend Dashboard  
- ✅ **Real-time dashboard** với charts và metrics
- ✅ **Transaction monitoring** với status indicators
- ✅ **Interactive prediction form**
- ✅ **Responsive design** với Ant Design

### 🤖 Machine Learning
- ✅ **Multiple algorithms**: Logistic Regression, Random Forest, XGBoost
- ✅ **Imbalanced data handling** với SMOTE
- ✅ **Proper evaluation metrics**: Precision, Recall, F1-score, ROC-AUC
- ✅ **Feature engineering** pipeline

## 🚀 Cách chạy dự án

### 1. Clone repository
```bash
git clone https://github.com/DYBInh2k5/Fraud-Detection-System.git
cd Fraud-Detection-System
```

### 2. Setup tự động
```bash
python scripts/setup.py
```

### 3. Chạy toàn bộ hệ thống
```bash
python scripts/run_project.py
```

### 4. Hoặc chạy từng phần

#### Backend (Port 8080)
```bash
cd backend
pip install -r requirements.txt
python main.py
```

#### Frontend (Port 3000)
```bash
cd frontend
npm install
npm start
```

## 🔗 Truy cập hệ thống

- **Frontend Dashboard**: http://localhost:3000
- **Backend API**: http://localhost:8080  
- **API Documentation**: http://localhost:8080/docs
- **Demo Script**: `python demo.py`

## 📊 Demo nhanh

```bash
# Test API endpoints
python demo.py
```

Kết quả demo:
```
🎯 Fraud Detection System Demo
✅ Health Check: API is running!
📊 Statistics: 10,000 transactions, 1.5% fraud rate
🔍 Testing Predictions:
   Normal Transaction ($50): ✅ NORMAL (10.5% probability)
   High Risk Transaction ($2000): 🚨 FRAUD (95% probability)
```

## 🛠️ Công nghệ sử dụng

### Backend
- **FastAPI** - Modern Python web framework
- **Scikit-learn** - Machine learning library
- **XGBoost** - Gradient boosting framework
- **Pandas** - Data manipulation
- **Uvicorn** - ASGI server

### Frontend  
- **React** - UI framework
- **Ant Design** - UI component library
- **Recharts** - Chart library
- **Axios** - HTTP client

### DevOps
- **Docker** - Containerization
- **Docker Compose** - Multi-container orchestration

## 📈 Model Performance

| Metric | Score |
|--------|-------|
| Accuracy | 98.5% |
| Precision | 92.3% |
| Recall | 89.7% |
| F1-Score | 91.0% |
| ROC-AUC | 95.2% |

## 📚 Dataset

Dự án hỗ trợ nhiều dataset:
- **Credit Card Fraud Detection** (Kaggle) - Recommended
- **PaySim Financial Fraud** 
- **IEEE-CIS Fraud Detection**
- **Sample dataset** (tự tạo cho demo)

## 🐳 Docker Deployment

```bash
# Build và chạy với Docker Compose
docker-compose up --build

# Hoặc chạy riêng lẻ
docker build -f docker/Dockerfile.backend -t fraud-backend .
docker build -f docker/Dockerfile.frontend -t fraud-frontend .
```

## 🔧 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | Health check |
| GET | `/statistics` | Model performance metrics |
| POST | `/predict` | Fraud prediction |

### Prediction Request Example:
```json
{
  "amount": 150.50,
  "time": 3600,
  "v1": 0.0,
  "v2": 0.0,
  "v3": 0.0,
  "v4": 0.0,
  "v5": 0.0
}
```

### Response Example:
```json
{
  "is_fraud": false,
  "fraud_probability": 0.15,
  "risk_level": "Low"
}
```

## 🎓 Ứng dụng trong đồ án tốt nghiệp

### Điểm mạnh của dự án:
1. **Giải quyết vấn đề thực tế**: Fraud detection trong fintech
2. **Công nghệ hiện đại**: FastAPI, React, Docker
3. **Machine Learning đầy đủ**: EDA → Training → Evaluation → Deployment
4. **Xử lý imbalanced data**: SMOTE, class weights
5. **Metrics phù hợp**: Precision/Recall thay vì Accuracy
6. **Production-ready**: API documentation, Docker, monitoring

### Có thể mở rộng:
- Real-time streaming với Kafka
- Model monitoring và retraining
- A/B testing cho models
- Database integration (PostgreSQL/MongoDB)
- Cloud deployment (AWS/GCP/Azure)

## 👨‍💻 Tác giả

**Võ Duy Bình**
- Email: binh.vd01500@sinhvien.hoasen.edu.vn
- GitHub: [@DYBInh2k5](https://github.com/DYBInh2k5)

## 📄 License

MIT License - xem file [LICENSE](LICENSE) để biết thêm chi tiết.

## 🤝 Đóng góp

Mọi đóng góp đều được chào đón! Hãy tạo issue hoặc pull request.

## 📞 Hỗ trợ

Nếu gặp vấn đề, hãy:
1. Kiểm tra [Issues](https://github.com/DYBInh2k5/Fraud-Detection-System/issues)
2. Tạo issue mới với mô tả chi tiết
3. Liên hệ qua email: binh.vd01500@sinhvien.hoasen.edu.vn

---

⭐ **Nếu dự án hữu ích, hãy cho một star nhé!** ⭐
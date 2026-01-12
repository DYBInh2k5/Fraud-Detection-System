import React, { useState, useEffect } from 'react';
import { Layout, Menu, Card, Row, Col, Statistic, Table, Button, Form, Input, message, Alert } from 'antd';
import { 
  DashboardOutlined, 
  TransactionOutlined, 
  WarningOutlined,
  CheckCircleOutlined,
  ExclamationCircleOutlined 
} from '@ant-design/icons';
import { LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer } from 'recharts';
import axios from 'axios';
import './App.css';

const { Header, Sider, Content } = Layout;

// Mock data cho demo
const mockTransactions = [
  { id: 1, amount: 150.50, time: '2024-01-12 10:30', status: 'Normal', probability: 0.05 },
  { id: 2, amount: 2500.00, time: '2024-01-12 11:15', status: 'Fraud', probability: 0.95 },
  { id: 3, amount: 75.25, time: '2024-01-12 12:00', status: 'Normal', probability: 0.12 },
  { id: 4, amount: 1200.00, time: '2024-01-12 13:45', status: 'Suspicious', probability: 0.68 },
];

const mockChartData = [
  { time: '00:00', fraud: 2, normal: 45 },
  { time: '04:00', fraud: 1, normal: 23 },
  { time: '08:00', fraud: 5, normal: 67 },
  { time: '12:00', fraud: 8, normal: 89 },
  { time: '16:00', fraud: 12, normal: 95 },
  { time: '20:00', fraud: 6, normal: 78 },
];

function App() {
  const [selectedMenu, setSelectedMenu] = useState('dashboard');
  const [statistics, setStatistics] = useState({});
  const [loading, setLoading] = useState(false);
  const [predictionResult, setPredictionResult] = useState(null);

  // Load statistics từ API
  useEffect(() => {
    fetchStatistics();
  }, []);

  const fetchStatistics = async () => {
    try {
      const response = await axios.get('/statistics');
      setStatistics(response.data);
    } catch (error) {
      console.error('Error fetching statistics:', error);
      // Fallback to mock data
      setStatistics({
        total_transactions: 10000,
        fraud_detected: 150,
        fraud_rate: 1.5,
        accuracy: 98.5,
        precision: 92.3,
        recall: 89.7,
        f1_score: 91.0
      });
    }
  };

  const handlePrediction = async (values) => {
    setLoading(true);
    try {
      const response = await axios.post('/predict', {
        amount: parseFloat(values.amount),
        time: parseInt(values.time || 0),
        v1: parseFloat(values.v1 || 0),
        v2: parseFloat(values.v2 || 0),
        v3: parseFloat(values.v3 || 0),
        v4: parseFloat(values.v4 || 0),
        v5: parseFloat(values.v5 || 0),
      });
      
      setPredictionResult(response.data);
      message.success('Prediction completed!');
    } catch (error) {
      message.error('Prediction failed: ' + error.message);
    } finally {
      setLoading(false);
    }
  };

  const renderDashboard = () => (
    <div>
      <Row gutter={16} style={{ marginBottom: 24 }}>
        <Col span={6}>
          <Card>
            <Statistic
              title="Total Transactions"
              value={statistics.total_transactions}
              prefix={<TransactionOutlined />}
            />
          </Card>
        </Col>
        <Col span={6}>
          <Card>
            <Statistic
              title="Fraud Detected"
              value={statistics.fraud_detected}
              prefix={<WarningOutlined />}
              valueStyle={{ color: '#cf1322' }}
            />
          </Card>
        </Col>
        <Col span={6}>
          <Card>
            <Statistic
              title="Fraud Rate"
              value={statistics.fraud_rate}
              suffix="%"
              precision={2}
              valueStyle={{ color: '#cf1322' }}
            />
          </Card>
        </Col>
        <Col span={6}>
          <Card>
            <Statistic
              title="Model Accuracy"
              value={statistics.accuracy}
              suffix="%"
              precision={1}
              valueStyle={{ color: '#3f8600' }}
            />
          </Card>
        </Col>
      </Row>

      <Row gutter={16} style={{ marginBottom: 24 }}>
        <Col span={12}>
          <Card title="Fraud Detection Over Time">
            <ResponsiveContainer width="100%" height={300}>
              <LineChart data={mockChartData}>
                <CartesianGrid strokeDasharray="3 3" />
                <XAxis dataKey="time" />
                <YAxis />
                <Tooltip />
                <Line type="monotone" dataKey="fraud" stroke="#ff4d4f" name="Fraud" />
                <Line type="monotone" dataKey="normal" stroke="#52c41a" name="Normal" />
              </LineChart>
            </ResponsiveContainer>
          </Card>
        </Col>
        <Col span={12}>
          <Card title="Model Performance Metrics">
            <Row gutter={16}>
              <Col span={12}>
                <Statistic title="Precision" value={statistics.precision} suffix="%" precision={1} />
              </Col>
              <Col span={12}>
                <Statistic title="Recall" value={statistics.recall} suffix="%" precision={1} />
              </Col>
            </Row>
            <Row gutter={16} style={{ marginTop: 16 }}>
              <Col span={12}>
                <Statistic title="F1-Score" value={statistics.f1_score} suffix="%" precision={1} />
              </Col>
              <Col span={12}>
                <Statistic title="Accuracy" value={statistics.accuracy} suffix="%" precision={1} />
              </Col>
            </Row>
          </Card>
        </Col>
      </Row>
    </div>
  );

  const renderTransactions = () => {
    const columns = [
      {
        title: 'Transaction ID',
        dataIndex: 'id',
        key: 'id',
      },
      {
        title: 'Amount ($)',
        dataIndex: 'amount',
        key: 'amount',
        render: (amount) => `$${amount.toFixed(2)}`,
      },
      {
        title: 'Time',
        dataIndex: 'time',
        key: 'time',
      },
      {
        title: 'Status',
        dataIndex: 'status',
        key: 'status',
        render: (status) => {
          let color = status === 'Fraud' ? 'red' : status === 'Suspicious' ? 'orange' : 'green';
          let icon = status === 'Fraud' ? <WarningOutlined /> : 
                    status === 'Suspicious' ? <ExclamationCircleOutlined /> : 
                    <CheckCircleOutlined />;
          return (
            <span style={{ color }}>
              {icon} {status}
            </span>
          );
        },
      },
      {
        title: 'Fraud Probability',
        dataIndex: 'probability',
        key: 'probability',
        render: (prob) => `${(prob * 100).toFixed(1)}%`,
      },
    ];

    return (
      <Card title="Recent Transactions">
        <Table 
          columns={columns} 
          dataSource={mockTransactions} 
          rowKey="id"
          pagination={{ pageSize: 10 }}
        />
      </Card>
    );
  };

  const renderPrediction = () => (
    <Row gutter={16}>
      <Col span={12}>
        <Card title="Transaction Prediction">
          <Form onFinish={handlePrediction} layout="vertical">
            <Form.Item
              label="Amount ($)"
              name="amount"
              rules={[{ required: true, message: 'Please input amount!' }]}
            >
              <Input type="number" step="0.01" placeholder="Enter transaction amount" />
            </Form.Item>
            
            <Form.Item label="Time (seconds)" name="time">
              <Input type="number" placeholder="Time since first transaction" />
            </Form.Item>
            
            <Row gutter={16}>
              <Col span={12}>
                <Form.Item label="V1" name="v1">
                  <Input type="number" step="0.01" placeholder="Feature V1" />
                </Form.Item>
              </Col>
              <Col span={12}>
                <Form.Item label="V2" name="v2">
                  <Input type="number" step="0.01" placeholder="Feature V2" />
                </Form.Item>
              </Col>
            </Row>
            
            <Row gutter={16}>
              <Col span={12}>
                <Form.Item label="V3" name="v3">
                  <Input type="number" step="0.01" placeholder="Feature V3" />
                </Form.Item>
              </Col>
              <Col span={12}>
                <Form.Item label="V4" name="v4">
                  <Input type="number" step="0.01" placeholder="Feature V4" />
                </Form.Item>
              </Col>
            </Row>
            
            <Form.Item label="V5" name="v5">
              <Input type="number" step="0.01" placeholder="Feature V5" />
            </Form.Item>
            
            <Form.Item>
              <Button type="primary" htmlType="submit" loading={loading} block>
                Predict Fraud
              </Button>
            </Form.Item>
          </Form>
        </Card>
      </Col>
      
      <Col span={12}>
        {predictionResult && (
          <Card title="Prediction Result">
            <Alert
              message={predictionResult.is_fraud ? "⚠️ FRAUD DETECTED" : "✅ NORMAL TRANSACTION"}
              description={
                <div>
                  <p><strong>Fraud Probability:</strong> {(predictionResult.fraud_probability * 100).toFixed(2)}%</p>
                  <p><strong>Risk Level:</strong> {predictionResult.risk_level}</p>
                </div>
              }
              type={predictionResult.is_fraud ? "error" : "success"}
              showIcon
            />
          </Card>
        )}
        
        <Card title="How to Use" style={{ marginTop: 16 }}>
          <p>1. Enter the transaction amount (required)</p>
          <p>2. Optionally fill in other features (V1-V5)</p>
          <p>3. Click "Predict Fraud" to get the result</p>
          <p>4. The model will return fraud probability and risk level</p>
        </Card>
      </Col>
    </Row>
  );

  const renderContent = () => {
    switch (selectedMenu) {
      case 'dashboard':
        return renderDashboard();
      case 'transactions':
        return renderTransactions();
      case 'prediction':
        return renderPrediction();
      default:
        return renderDashboard();
    }
  };

  return (
    <Layout style={{ minHeight: '100vh' }}>
      <Sider theme="dark">
        <div style={{ padding: '16px', color: 'white', textAlign: 'center' }}>
          <h3>Fraud Detection</h3>
        </div>
        <Menu
          theme="dark"
          selectedKeys={[selectedMenu]}
          onClick={({ key }) => setSelectedMenu(key)}
          items={[
            {
              key: 'dashboard',
              icon: <DashboardOutlined />,
              label: 'Dashboard',
            },
            {
              key: 'transactions',
              icon: <TransactionOutlined />,
              label: 'Transactions',
            },
            {
              key: 'prediction',
              icon: <WarningOutlined />,
              label: 'Predict',
            },
          ]}
        />
      </Sider>
      
      <Layout>
        <Header style={{ background: '#fff', padding: '0 24px' }}>
          <h2 style={{ margin: 0 }}>Fraud Detection System</h2>
        </Header>
        
        <Content style={{ margin: '24px', background: '#f0f2f5' }}>
          {renderContent()}
        </Content>
      </Layout>
    </Layout>
  );
}

export default App;
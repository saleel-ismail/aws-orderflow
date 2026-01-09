# 🚀 Smart Order System

Smart Order System is a serverless order processing application built using AWS services.  
It allows users to create orders from a web interface and automatically processes them using a workflow-based backend.

---

## ✨ Features
- Create customer orders
- Serverless backend (no EC2)
- Workflow orchestration using AWS Step Functions
- Order confirmation email using Amazon SES
- Notification publishing using Amazon SNS

---

## 🏗️ Architecture

User → Frontend → API Gateway → Lambda → Step Functions  
→ Process Order Lambda  
→ Amazon SES (Email)  
→ Amazon SNS (Notification)

---

## 🛠️ Technologies Used

### ⚙️ Backend
- AWS Lambda (Python)
- API Gateway (REST API)
- AWS Step Functions
- Amazon SES
- Amazon SNS
- IAM
- CloudWatch

### 🎨 Frontend
- HTML
- CSS
- JavaScript

---

## 📂 Project Structure

smart-order-system  
├── frontend  
│   └── index.html  
├── backend  
│   ├── create_order_lambda.py  
│   ├── process_order_lambda.py  
│   └── send_order_email_lambda.py  
├── step-functions  
│   └── sending-order.json  
└── README.md  

---

## 🔌 API Endpoint

POST /create-order

Sample request body:

{
  "orderId": "101",
  "customerEmail": "example@email.com",
  "amount": 300
}

---

## 🧪 Testing
- Browser frontend
- Postman
- AWS Lambda test events
- Step Functions execution history
- CloudWatch logs

---

## 🎯 Learning Outcomes
- Serverless application design
- API Gateway and Lambda integration
- Workflow orchestration with Step Functions
- Sending transactional emails using SES
- Publishing notifications using SNS
- Debugging real-world AWS serverless issues
- Git and GitHub usage

---

## 👤 Author
Ismail Saleel

# 🤖 AI-Powered Kubernetes Microservices Monitoring System

## 🚀 Overview

This project demonstrates a complete **DevOps + AI system** deployed on AWS EC2 using K3s.
It includes microservices, Kubernetes orchestration, and an AI-powered monitoring system that detects failures and analyzes logs in real time.

---

## 🏗️ Architecture

* Auth Service (Login + Health)
* Product Service (Product API)
* Order Service (Order API)
* AI Monitor (Health + Log Analysis + Dashboard)

---

## ⚙️ Tech Stack

* Python (Microservices + AI Monitor)
* Docker (Containerization)
* Kubernetes (K3s)
* AWS EC2 (Deployment)
* Ingress (API Gateway)
* AI Logic (Log Analysis + Monitoring)

---

## 🔥 Features

* Microservices architecture
* Kubernetes deployment with NodePort & Ingress
* Real-time health monitoring
* AI-based log analysis
* Dashboard UI for live monitoring
* Failure detection & anomaly alerts

---

## 📦 Setup Instructions

### 1. Build Docker Images

docker build -t auth-service ./auth-service
docker build -t product-service ./product-service
docker build -t order-service ./order-service
docker build -t ai-monitor ./ai-monitor

### 2. Import to K3s

sudo docker save auth-service | sudo k3s ctr images import -

### 3. Deploy to Kubernetes

kubectl apply -f k8s/

### 4. Access Services

* Auth → http://<IP>:30001
* Product → http://<IP>:30002
* Order → http://<IP>:30003
* AI Dashboard → http://<IP>:30010

---

## 🤖 AI Monitoring

The system:

* Monitors service health
* Fetches Kubernetes logs
* Detects anomalies (errors, failures, latency)
* Displays insights in real-time

---

## 💼 Use Case

This project simulates real-world DevOps + AI monitoring systems used in production environments.

---

## 👨‍💻 Author

Abhishek ( DevOps Engineer)


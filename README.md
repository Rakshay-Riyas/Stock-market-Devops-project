# Stock Market Application — DevOps Project

## Project Overview

A beginner-level DevOps project inspired by stock market applications. This project demonstrates application development, containerization, Kubernetes orchestration, manual scaling, self-healing and traffic distribution.

## Technologies Used

- Python
- Flask REST API
- Docker
- Kubernetes
- Minikube
- Linux (Ubuntu)
- Git and GitHub

## Architecture

User → Kubernetes Service → Application Pods → Flask REST API

Deployment → ReplicaSet → Application Pods

## Features

- REST API for sample stock market information
- Docker containerization
- Kubernetes Pod and Deployment configuration
- ClusterIP and NodePort Services
- Manual horizontal scaling
- Automatic Pod replacement
- Basic traffic distribution
- Application log monitoring

## Run Locally

```bash
pip install -r requirements.txt
python3 app.py
```

## Docker Deployment

```bash
docker build -t stock-app:v1 .
docker run -d -p 5000:5000 --name stock-container stock-app:v1
```

## Kubernetes Deployment

```bash
minikube start --driver=docker
minikube image load stock-app:v1
kubectl apply -f deployment.yaml
kubectl apply -f service.yaml
kubectl get all
```

## Application Testing

```bash
curl http://$(minikube ip):30080/stocks
```

## Manual Scaling

```bash
kubectl scale deployment stock-deployment --replicas=5
```

## Future Enhancements

- AWS EC2 deployment
- GitHub Actions CI/CD
- Terraform infrastructure provisioning
- Kubernetes Horizontal Pod Autoscaler
- Prometheus and Grafana monitoring
- Performance load testing

## Disclaimer

This is an educational project using static sample stock prices. It is not connected to a live stock exchange or production trading system.

## Author

Rakshay Kanna

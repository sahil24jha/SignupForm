#🚀 Signup Application (Flask + MongoDB + Kubernetes)
A full-stack Signup Web Application built with Flask, MongoDB, containerized using Docker, and deployed on Kubernetes.


#⚙️ Tech Stack
Layer	                 Technology
Frontend	             Flask (HTML Templates)
Backend	               Flask REST API
Database	             MongoDB
Container	             Docker
Orchestration	         Kubernetes


#📁 Project Structure
.
├── frontend/
│   ├── app.py
│   ├── templates/
│   ├── requirements.txt
│   └── Dockerfile
│
├── backend/
│   ├── app.py
│   ├── connections.py
│   ├── requirements.txt
│   └── Dockerfile
│
├── k8s/
│   ├── frontend.yaml
│   ├── backend.yaml
│
└── README.md


#✨ Features
✅ User signup form
✅ Backend API integration
✅ MongoDB data storage
✅ Dockerized services
✅ Kubernetes deployment
✅ Service-to-service communication via DNS


#🐳 Docker Setup

🔨 Build Images
```bash
docker build -t signup-frontend .
docker build -t signup-backend .
```

📤 Push to Docker Hub
```bash
docker tag signup-frontend <your-username>/signup-frontend
docker push <your-username>/signup-frontend

docker tag signup-backend <your-username>/signup-backend
docker push <your-username>/signup-backend
```

#☸️ Kubernetes Deployment

1️⃣ Create Namespace
```bash
kubectl create namespace signup
```

2️⃣ Deploy Resources
```bash
kubectl apply -f k8s/backend.yaml
kubectl apply -f k8s/frontend.yaml

or

kubectl apply -f k8s/
```

3️⃣ Verify Deployment
```bash
kubectl get pods -n signup
kubectl get svc -n signup
```

#🔗 Service Communication (Important)

Kubernetes uses internal DNS:

http://<service-name>.<namespace>.svc.cluster.local:<port>
Example:
http://signup-backend.signup.svc.cluster.local:9000

🌐 Access Application
🔹 Option 1: Port Forward
```bash
kubectl port-forward svc/signup-frontend 8080:80 -n signup
```

👉 Open: http://localhost:8080

#🚀 Future Enhancements
🔐 Authentication (JWT / OAuth)
🌍 Ingress Controller (NGINX)
☁️ Deploy on AWS EKS
🔄 CI/CD Pipeline (GitHub Actions)
💾 Persistent Volumes for MongoDB

#👨‍💻 Author
Sahil Jha

#⭐ Support
If you like this project:
⭐ Star this repo
🍴 Fork it
🛠️ Contribute

# Kubernetes Demo: Two Python Services

## 📌 Overview
This project demonstrates deploying two simple Python applications into Kubernetes and allowing them to communicate with each other via **Kubernetes Services**.

The primary goal is to learn:
- Kubernetes **Deployments** & Pod management
- Pod-to-Pod communication using **Services**
- Service discovery inside the cluster
- Debugging connectivity issues
- Recognizing points of failure in Kubernetes networking

---

## 🏗 Project Structure
├── k8-manifests.yaml # Combined Kubernetes manifests (Deployments + Services)
├── main.py # Optional playground script
├── service-a
│ ├── Dockerfile
│ ├── init.py
│ ├── firstApp.py # Flask app (runs on port 5001, calls Service B)
│ └── requirements.txt
└── service-b
├── Dockerfile
├── init.py
├── second-app.py # Flask app (runs on port 5002, returns JSON)
└── requirements.txt


---

## 🛠️ Step 1: Prerequisites

Make sure you have the following installed:

- [Docker](https://docs.docker.com/get-docker/)  
- [Kind](https://kind.sigs.k8s.io/docs/user/quick-start/)  
- [Kubectl](https://kubernetes.io/docs/tasks/tools/)  
- Python 3.10+ (only needed for local testing)

---

## 🚀 Step 2: Run Services Locally (Optional)

To verify apps work before containerizing:

```bash
# Service B
cd service-b
pip install -r requirements.txt
python second-app.py
# Runs on http://127.0.0.1:5002/process

# Service A (in another terminal)
cd service-a
pip install -r requirements.txt
python firstApp.py
# Runs on http://127.0.0.1:5001/call-b

curl http://127.0.0.1:5001/call-b
# Expected: {"service":"b","status":"ok"}
```
## 🛠Step 3: Build Docker Images
# Build both services
docker build -t service-a:0.1 ./service-a
docker build -t service-b:0.1 ./service-b

# Verify
docker images | grep service-


docker run -p 5001:5001 service-a:0.1
docker run -p 5002:5002 service-b:0.1



## 🛠 Step 4: Setup Kubernetes with Kind
# Create a cluster
kind create cluster --name first-k8-deployement

# Verify cluster is ready
kubectl cluster-info
kubectl get nodes

## 🛠 Load Docker Images into Kind

kind load docker-image service-a:0.1 --name first-k8-deployment
kind load docker-image service-b:0.1 --name first-k8-deployement


## 🛠 Deploy to Kubernetes

Apply the manifests:
~~~ shell
kubectl apply -f k8-manifests.yaml
~~~ 

check deployments and pods
~~~ shell
kubectl get deployments
kubectl get pods
kubectl get services
~~~ 

## 🛠 Verify Communication
check endpoints for service-b:
~~~ shell
kubectl get endpoints service-b -o yaml
~~~ 
exec into service-a pod and curl service-b:

~~~ shell
kubectl exec -it <service-a-pod-name> -- curl http://service-b:5002/process
~~~
to get the <service-a-pod-name>
~~~ sh
kubectl get pods -l app <service-name> -o name
~~~

### 🛠️ Debugging Points of Failure:

1. Pods not starting:
~~~shell
kubectl describe pod <podname> 
kubectl logs <podname>
~~~

2. Service has no endpoints:
~~~shell
kubectl get pods -o wide 
kubectl get endpoints <service>
~~~

3. wrong image name/tag

ensure 
~~~shell
kind load docker-image  #was used 
~~~
and manifests reference service-a:0.1 etc

4. Networking issues between pods

kubectl exec into the pod and test curl using the service name

### 🛠️ Logs and Monitoring:

~~~shell
kubectl logs <podname>
kubectl logs -f <podname>
~~~

Monitoring options

Prometheus
 (metrics collection)

Grafana
 (dashboards)

Splunk
 or ELK Stack
 (log aggregation)

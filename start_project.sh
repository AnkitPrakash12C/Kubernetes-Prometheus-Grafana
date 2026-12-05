#!/bin/bash

echo "🚀 Starting Minikube with optimized resources..."
minikube start --memory=3072 --cpus=2

echo "🔐 Injecting Gemini API Secret..."
kubectl create secret generic gemini-api-key \
  --from-literal=GEMINI_API_KEY='AIzaSyBHgT4ZBhEC9haJ6LwQWULn7WZDVr9OmEQ' \
  --dry-run=client -o yaml | kubectl apply -f -

echo "📊 Deploying Lean Observability Stack..."
# Using the specific 'no-webhook' flags that fixed our 403/TLS errors
helm upgrade --install monitoring prometheus-community/kube-prometheus-stack \
  --namespace monitoring --create-namespace \
  --set prometheus.prometheusSpec.resources.limits.memory=500Mi \
  --set grafana.resources.limits.memory=300Mi \
  --set prometheusOperator.admissionWebhooks.enabled=false \
  --set prometheusOperator.admissionWebhooks.patch.enabled=false \
  --set prometheusOperator.tls.enabled=false \
  --set alertmanager.enabled=false \
  --set nodeExporter.enabled=false

echo "🏗️ Deploying MedInsight App & Storage..."
kubectl apply -f k8s/pvc.yaml
kubectl apply -f k8s/deployment.yaml
kubectl apply -f k8s/service.yaml

echo "⚖️ Implementing Auto-scaling (Unit VI)..."
kubectl autoscale deployment medinsight-app --cpu-percent=50 --min=1 --max=3

echo "⏳ Waiting for Prometheus Operator to spawn the database..."
kubectl wait --for=condition=Ready pod -l app.kubernetes.io/name=prometheus -n monitoring --timeout=300s

echo "--------------------------------------------------------"
echo "✅ SYSTEM ONLINE"
echo "🔗 Grafana: http://localhost:3000 (admin / $(kubectl get secret -n monitoring monitoring-grafana -o jsonpath='{.data.admin-password}' | base64 --decode))"
echo "--------------------------------------------------------"

# Open the tunnels
kubectl port-forward -n monitoring svc/monitoring-grafana 3000:80 &
minikube service medinsight-service
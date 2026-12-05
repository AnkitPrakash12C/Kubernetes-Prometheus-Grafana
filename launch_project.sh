#!/bin/bash

echo "🔐 Injecting Gemini API Secret..."
# Replace 'your_api_key_here' with your actual Gemini Key before running
kubectl create secret generic gemini-api-key \
  --from-literal=GEMINI_API_KEY='AIzaSyBHgT4ZBhEC9haJ6LwQWULn7WZDVr9OmEQ' \
  --dry-run=client -o yaml | kubectl apply -f -

echo "📊 Deploying Observability Stack (Lean Version)..."
helm repo add prometheus-community https://prometheus-community.github.io/helm-charts
helm repo update

# Adjusted memory limits for your 2.8GB Minikube allocation
helm upgrade --install monitoring prometheus-community/kube-prometheus-stack \
  --namespace monitoring --create-namespace \
  --set prometheus.prometheusSpec.resources.requests.memory=150Mi \
  --set prometheus.prometheusSpec.resources.limits.memory=300Mi \
  --set grafana.resources.requests.memory=150Mi

echo "🏗️ Deploying Medi Assistant Helm Chart..."
helm upgrade --install pdf-assistant ./pdf-assistant-chart

echo "🌐 Finalizing Access..."
MINIKUBE_IP=$(minikube ip)
echo "--------------------------------------------------------"
echo "✅ DEPLOYMENT COMPLETE"
echo "📍 UPDATE HOSTS: Add '$MINIKUBE_IP pdf-assistant.local' to your Windows hosts file"
echo "🔗 APP URL: http://pdf-assistant.local"
echo "--------------------------------------------------------"

# Keep the tunnels running
kubectl port-forward -n monitoring svc/monitoring-grafana 3000:80 &
minikube service pdf-assistant-service
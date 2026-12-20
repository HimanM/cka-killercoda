#!/usr/bin/env bash
set -euo pipefail
source "$HOME/fault/env"
test "$(kubectl config current-context)" = kind-exam
test "$(kubectl --request-timeout=6s get ns kube-system -o jsonpath='{.metadata.uid}')" = "$(cat "$HOME/fault/uid")"
test "$(kubectl get --raw=/readyz)" = ok
kubectl wait --for=condition=Ready node/exam-control-plane --timeout=4s
test "$(kubectl -n kube-flannel get ds kube-flannel-ds -o jsonpath='{.status.numberReady}')" = 1
kubectl -n drill wait --for=condition=Ready pod/probe --timeout=5s
kubectl -n drill exec probe -- nslookup kubernetes.default.svc.cluster.local
case "$1" in
 B1|B2) kubectl -n kube-flannel rollout status ds/kube-flannel-ds --timeout=4s ;;
 B3) test "$(kubectl -n kube-system get svc kube-dns -o jsonpath='{.spec.selector.k8s-app}')" = kube-dns ;;
 B4) docker exec exam-control-plane grep -q -- '--etcd-servers=https://127.0.0.1:2379' /etc/kubernetes/manifests/kube-apiserver.yaml ;;
 B5) test "$(kubectl -n kube-system get ds kube-proxy -o jsonpath='{.status.numberReady}')" = 1
     kubectl -n drill exec probe -- wget -T 3 -qO- http://site/ | grep -q 'Welcome to nginx' ;;
 B6) kubectl -n drill wait --for=condition=Ready pod/waiting --timeout=5s
     docker exec exam-control-plane test -s /etc/kubernetes/manifests/kube-scheduler.yaml ;;
 *) exit 2 ;;
esac


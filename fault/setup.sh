#!/usr/bin/env bash
# Only a newly created kind cluster is targeted. Never use an ambient kubeconfig.
set -euo pipefail
umask 077
case "$1" in B[1-6]) ;; *) exit 2;; esac
test "$(uname -sm)" = 'Linux x86_64'
docker info >/dev/null
if docker info --format '{{json .SecurityOptions}}' | grep -q rootless; then
  echo 'Use a fresh Ubuntu 4GB playground with system Docker and cgroup delegation.' >&2
  exit 1
fi
src="$(cd "$(dirname "$0")" && pwd)"
mkdir "$HOME/fault"
cd "$HOME/fault"
mkdir bin
cat >env <<'END'
export KUBECONFIG="$HOME/fault/config"
export PATH="$HOME/fault/bin:$PATH"
alias k=kubectl
END
source ./env
curl -fLsS --retry 2 https://github.com/kubernetes-sigs/kind/releases/download/v0.33.0/kind-linux-amd64 -o bin/kind
curl -fLsS --retry 2 https://dl.k8s.io/release/v1.37.0/bin/linux/amd64/kubectl -o bin/kubectl
curl -fLsS --retry 2 https://github.com/flannel-io/flannel/releases/download/v0.29.0/kube-flannel.yml -o original.yml
sha256sum -c <<'DIGEST'
aee6151561422756b764a4ae28e7f44cda5af5a9eead3cc9985112b1de8d8e0d  bin/kind
6129359f4e1f3848a5572ccb0b26cf28b8ca08cef38c95a765b2f64a2c961a2f  bin/kubectl
7d26cd507c544cadf9efc2f13f48e9820bc2e593cdd0ea3149f3649c50799b5e  original.yml
DIGEST
chmod 700 bin/kind bin/kubectl
sed 's@10\.244\.0\.0/16@10.77.0.0/16@g' original.yml >flannel.yaml
grep -q 10.77.0.0/16 flannel.yaml
kind create cluster --name exam --config "$src/cluster.yaml" --kubeconfig "$KUBECONFIG" \
  --image kindest/node:v1.37.0@sha256:a1ed56cfb0e7b93589bdf97c8cd566405a265939e3620fc4f5de89adff580ae5
test "$(kubectl config current-context)" = kind-exam
test "$(kubectl get nodes -o name)" = node/exam-control-plane
kubectl get ns kube-system -o jsonpath='{.metadata.uid}' >uid
kubectl create ns drill
if test "$1" != B1; then
  kubectl apply -f flannel.yaml
  kubectl -n kube-flannel rollout status ds/kube-flannel-ds --timeout=180s
  kubectl wait --for=condition=Ready node/exam-control-plane --timeout=180s
  kubectl -n kube-system rollout status deployment/coredns --timeout=180s
fi
kubectl -n drill run probe --image=busybox:1.36 --restart=Never -- sleep 7200
if test "$1" != B1; then
  kubectl -n drill wait --for=condition=Ready pod/probe --timeout=180s
  kubectl -n drill exec probe -- nslookup kubernetes.default
fi
case "$1" in
 B2)
   kubectl -n kube-flannel delete ds kube-flannel-ds --wait=true
   ;;
 B3)
   kubectl -n kube-system patch svc kube-dns --type=merge -p '{"spec":{"selector":{"k8s-app":"missing-dns"}}}'
   ;;
 B4)
   docker exec exam-control-plane cp /etc/kubernetes/manifests/kube-apiserver.yaml /root/api.original
   docker exec exam-control-plane grep -q -- '--etcd-servers=https://127.0.0.1:2379' /root/api.original
   docker exec exam-control-plane sed -i 's@127.0.0.1:2379@127.0.0.1:2399@' /etc/kubernetes/manifests/kube-apiserver.yaml
   sleep 28
   ;;
 B5)
   kubectl -n kube-system patch ds kube-proxy --type=merge -p '{"spec":{"template":{"spec":{"nodeSelector":{"drill.invalid/pool":"retired"}}}}}'
   kubectl -n kube-system wait --for=delete pod -l k8s-app=kube-proxy --timeout=100s || test -z "$(kubectl -n kube-system get pod -l k8s-app=kube-proxy -o name)"
   kubectl -n drill create deployment site --image=nginx:1.27
   kubectl -n drill expose deployment site --port=80
   ;;
 B6)
   docker exec exam-control-plane mv /etc/kubernetes/manifests/kube-scheduler.yaml /root/kube-scheduler.yaml
   sleep 30
   kubectl -n drill run waiting --image=nginx:1.27
   ;;
esac


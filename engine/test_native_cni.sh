#!/usr/bin/env bash
# Disposable two-node analogue of Killercoda. Only the host adapter is replaced.
set -euo pipefail
test "${GITHUB_ACTIONS:-}" = true
export KUBECONFIG="$RUNNER_TEMP/b1.conf"
cd "$RUNNER_TEMP"
curl -fsSL --retry 3 https://github.com/kubernetes-sigs/kind/releases/download/v0.33.0/kind-linux-amd64 -o kind
echo 'aee6151561422756b764a4ae28e7f44cda5af5a9eead3cc9985112b1de8d8e0d  kind' | sha256sum -c -
chmod +x kind
cat > b1.yaml <<'EOF'
kind: Cluster
apiVersion: kind.x-k8s.io/v1alpha4
networking:
  disableDefaultCNI: true
  kubeProxyMode: none
nodes:
  - role: control-plane
  - role: worker
EOF
./kind create cluster --name b1 --config b1.yaml \
  --image kindest/node:v1.37.0@sha256:a1ed56cfb0e7b93589bdf97c8cd566405a265939e3620fc4f5de89adff580ae5
test "$(kubectl config current-context)" = kind-b1
trap 'kubectl get nodes; kubectl get pods -A -o wide; kubectl -n kube-system logs ds/cilium -c cilium-agent --tail=15 || true' ERR
ip=$(kubectl get node b1-control-plane -o jsonpath='{.status.addresses[?(@.type=="InternalIP")].address}')
test -n "$ip"
curl -fsSL --retry 3 https://helm.cilium.io/cilium-1.20.3.tgz -o stock.tgz
echo '0805a5273118c436c9772bb9566d87ec558d8b25cc2ce5dc32918ecdd36f2c7c  stock.tgz' | sha256sum -c -
helm install cilium stock.tgz -n kube-system --set kubeProxyReplacement=true --set k8sServiceHost="$ip" \
  --set k8sServicePort=6443 --set operator.replicas=1 --set ipam.mode=kubernetes \
  --set cgroup.autoMount.enabled=false --set cgroup.hostRoot=/sys/fs/cgroup
kubectl -n kube-system rollout status ds/cilium --timeout=260s
kubectl wait nodes --all --for=condition=Ready --timeout=120s
kubectl -n kube-system rollout status deploy/coredns --timeout=160s
export PYTHONPATH="$GITHUB_WORKSPACE/engine"
python3 - <<'PY'
import native_cni as c, json
from exam import call
assert c.k('config','current-context')=='kind-b1'
def host(node,cmd):
    assert node in ('b1-control-plane','b1-worker')
    return call('docker','exec',node,'sh','-ec',cmd,seconds=80)
c.hosts=host
s={'worker':'b1-worker','ns':{}}
c.stage(s)
assert c.no_network() and not c.check(s)
print('Both kubelets report missing CNI. Unsolved B1 rejected.')
c.Path('state.json').write_text(json.dumps(s))
PY
helm install cilium ~/network/cilium.tgz -n kube-system -f ~/network/values.yaml
kubectl -n kube-system rollout status ds/cilium --timeout=240s
kubectl wait nodes --all --for=condition=Ready --timeout=160s
kubectl -n kube-system rollout status deploy/cilium-operator --timeout=150s
kubectl -n kube-system rollout status deploy/coredns --timeout=150s
kubectl -n drill wait pod/probe --for=condition=Ready --timeout=160s
kubectl -n drill get pod probe -o wide
python3 - <<'PY'
import json, native_cni as c
s=json.loads(c.Path('state.json').read_text())
c.until(lambda:c.check(s),'B1 DNS via the Service',90)
assert not c.check(dict(s,probe='replaced'))
print('B1 passed after reinstall. Wrong probe UID rejected.')
PY

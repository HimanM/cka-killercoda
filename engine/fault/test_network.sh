#!/usr/bin/env bash
# Run each hosted launcher on a fresh CI runner. The nested cluster is the lab.
set -euo pipefail
test "${GITHUB_ACTIONS:-}" = true
case "$1" in
  B1) lab=course-b/b1 ;;
  L24a) lab=network-labs/l24a ;;
  B2) lab=course-b/b2 ;;
  *) exit 2 ;;
esac
if docker inspect exam-control-plane >/dev/null 2>&1; then exit 1; fi
mkdir -p "$HOME"
sed 's|^git clone .*|cp -R . "$HOME/cka-killercoda"|' "$lab/background.sh" > "$HOME/launcher.sh"
bash "$HOME/launcher.sh" </dev/null
test -f "$HOME/.cka-start/ready"
test -s "$HOME/.cka-start/question"
source "$HOME/fault/env"
test "$(kubectl config current-context)" = kind-exam
kubectl -n drill get sa default
test "$(kubectl -n drill get pod probe -o jsonpath='{.spec.serviceAccountName}')" = default
test -z "$(kubectl -n kube-flannel get ds kube-flannel-ds --ignore-not-found -o name)"
if [[ $1 != B2 ]]; then
  test "$(kubectl get node exam-control-plane -o jsonpath='{.status.conditions[?(@.type=="Ready")].status}')" = False
  test -z "$(kubectl -n drill get pod probe -o jsonpath='{.status.podIP}')"
fi
if bash "$lab/verify.sh"; then echo 'Unsolved exercise passed'; exit 1; fi
kubectl apply -f ~/fault/flannel.yaml
kubectl -n kube-flannel rollout status ds/kube-flannel-ds --timeout=180s
kubectl wait --for=condition=Ready node/exam-control-plane --timeout=180s
kubectl -n kube-system rollout status deploy/coredns --timeout=180s
kubectl -n drill wait --for=condition=Ready pod/probe --timeout=180s
kubectl -n drill get pod probe -o wide
test -n "$(kubectl -n drill get pod probe -o jsonpath='{.status.podIP}')"
if [[ $1 == B2 ]]; then
  if bash "$lab/verify.sh"; then echo 'Missing fresh Pod passed'; exit 1; fi
  kubectl -n drill run fresh --image=busybox:1.36 --restart=Never -- sleep 3600
  kubectl -n drill wait --for=condition=Ready pod/fresh --timeout=120s
fi
# Wait for Service forwarding to reach the newly created CoreDNS endpoints.
ip=$(kubectl -n default get svc kubernetes -o jsonpath='{.spec.clusterIP}')
for attempt in {1..15}; do
  if kubectl -n drill exec probe -- nslookup kubernetes.default.svc.cluster.local | grep -F "Address: $ip"; then
    bash "$lab/verify.sh"
    exit 0
  fi
  sleep 2
done
echo 'DNS did not return the Kubernetes Service address.' >&2
exit 1

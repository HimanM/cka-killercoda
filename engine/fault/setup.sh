#!/usr/bin/env bash
# Only a newly created kind cluster is targeted. Never use an ambient kubeconfig.
set -euo pipefail
umask 077
case "$1" in A35|B[1-6]|L[0-9]*[ab]|T[0-9]*|m[0-9]*|J[0-9]*) ;; *) exit 2;; esac
case "$1" in A35|L2a|L7a|L7b|L11b|L13a|L19b|L24b|L25a|L25b|L26a|L26b|L28a|L28b|T8|J2|J3|J7|J9|J28|m12) count=2;; *) count=1;; esac
case "$1" in L24a) set -- B1;; esac
test "$(uname -sm)" = 'Linux x86_64'
docker info >/dev/null
if docker info --format '{{json .SecurityOptions}}' | grep -q rootless; then
  echo 'Use a fresh Ubuntu 4GB playground with system Docker and cgroup delegation.' >&2
  exit 1
fi
# Flannel's bridge needs conntrack on replies to same-node Service traffic.
# Only load a missing module on a disposable hosted VM or the CI runner.
if [[ $1 != A35 && ! -e /proc/sys/net/bridge/bridge-nf-call-iptables ]]; then
  if [[ ${GITHUB_ACTIONS:-} == true ]] || pgrep -x kc-terminal >/dev/null; then
    modprobe br_netfilter
  else
    echo 'Flannel requires br_netfilter. Use a disposable Killercoda lab with that kernel module.' >&2
    exit 1
  fi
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
cp "$src/cluster.yaml" cluster.yaml
# Use kind's native CNI for the upgrade. No Flannel fault is involved.
if test "$1" = A35; then
  sed -i 's/disableDefaultCNI: true/disableDefaultCNI: false/' cluster.yaml
fi
if [ "$count" = 2 ]; then
  printf 'nodes:\n- role: control-plane\n- role: worker\n' >>cluster.yaml
fi
kind create cluster --name exam --config cluster.yaml --kubeconfig "$KUBECONFIG" \
  --image kindest/node:v1.37.0@sha256:a1ed56cfb0e7b93589bdf97c8cd566405a265939e3620fc4f5de89adff580ae5
test "$(kubectl config current-context)" = kind-exam
test "$(kubectl get nodes -o name | wc -l)" = "$count"
kubectl get node exam-control-plane
for node in $(kind get nodes --name exam); do
  test "$(docker inspect -f '{{ index .Config.Labels "io.x-k8s.kind.cluster" }}' "$node")" = exam
  docker inspect -f '{{.Id}}' "$node" > "$node.id"
  if [[ $1 != A35 ]]; then
    docker exec "$node" sysctl -w net.bridge.bridge-nf-call-iptables=1
  fi
  if ! docker exec "$node" test -x /opt/cni/bin/bridge; then
    curl -fLsS --retry 2 https://github.com/containernetworking/plugins/releases/download/v1.7.1/cni-plugins-linux-amd64-v1.7.1.tgz -o plugins.tgz
    echo "1a28a0506bfe5bcdc981caf1a49eeab7e72da8321f1119b7be85f22621013098  plugins.tgz" | sha256sum -c -
    mkdir -p plugins
    tar -xzf plugins.tgz -C plugins ./bridge ./host-local ./portmap
    docker cp plugins/. "$node:/opt/cni/bin/"
  fi
done
kubectl get ns kube-system -o jsonpath='{.metadata.uid}' >uid
kubectl create ns drill
# A namespace can exist before the controller creates its default account.
# B1 and L24a deliberately have no CNI yet, so waiting for node readiness here
# would deadlock the exercise. Only wait for the prerequisite for Pod admission.
if ! kubectl -n drill wait --for=create serviceaccount/default --timeout=90s; then
  echo 'Cannot create drill/probe because drill/default is unavailable.' >&2
  kubectl -n drill get serviceaccounts >&2 || true
  kubectl -n kube-system get pods -l component=kube-controller-manager >&2 || true
  exit 1
fi
if test "$1" != B1; then
  if test "$1" != A35; then
    kubectl apply -f flannel.yaml
    kubectl -n kube-flannel rollout status ds/kube-flannel-ds --timeout=180s
  fi
  kubectl wait --for=condition=Ready node --all --timeout=180s
  kubectl -n kube-system rollout status deployment/coredns --timeout=180s
fi
kubectl -n drill run probe --image=busybox:1.36 --restart=Never -- sleep 7200
if test "$1" != B1; then
  kubectl -n drill wait --for=condition=Ready pod/probe --timeout=180s
  # BusyBox may skip the search path for a partially qualified name.
  for attempt in $(seq 1 15); do
    if kubectl --request-timeout=8s -n drill exec probe -- nslookup kubernetes.default.svc.cluster.local; then
      exit 0
    fi
    sleep 2
  done
  echo 'DNS failed on the new cluster before any fault was applied.' >&2
  exit 1
fi

#!/usr/bin/env bash
# CI only. One hosted launcher per disposable two-node cluster.
set -euo pipefail
test "${GITHUB_ACTIONS:-}" = true
test "$(kubectl config current-context)" = kind-p6
test "$(kubectl get nodes -o name | wc -l)" -eq 2
id=$1
case $id in
  W7|W12|W18|m13|m16|N27|X23a|F3|T10|L3a|L20a) ;;
  *) exit 2 ;;
esac
lab=$(awk -v id="[$id]" 'index($2,id"(")==1 {print $2}' CATALOG.md | cut -d '(' -f2 | sed 's|/task.md).*||')
test -s "$lab/background.sh"
mkdir -p "$HOME"
sed 's|^git clone .*|cp -R . "$HOME/cka-killercoda"|' "$lab/background.sh" | bash
test -s "$HOME/.cka-start/question"
test -e "$HOME/.cka-start/ready"
bash "$lab/verify.sh" && { echo "Unsolved task passed"; exit 1; }
# Read YAML directly from the published answer. Never execute Markdown commands.
example() {
  python3 - "$id" <<'PY'
import json, sys
s=json.load(open("engine/answers/help.json"))[sys.argv[1]]["solution"]
print(s.split("```yaml\n",1)[1].split("\n```",1)[0])
PY
}
case $id in
  W7|m13)
    # An equivalent sleep interval must pass. A different reader mount must fail.
    example | sed 's|mountPath: /logs|mountPath: /wrong|' | kubectl apply -f -
    kubectl -n shop wait pod/logger --for=condition=Ready --timeout=90s
    bash "$lab/verify.sh" && exit 1
    kubectl -n shop delete pod/logger --wait=true --grace-period=1
    example | sed 's/sleep 60/sleep 12/' | kubectl apply -f -
    kubectl -n shop wait pod/logger --for=condition=Ready --timeout=90s
    bash "$lab/verify.sh" && { echo "Accepted without a writer restart"; exit 1; }
    kubectl -n shop wait pod/logger --for=jsonpath='{.status.containerStatuses[?(@.name=="writer")].restartCount}'=1 --timeout=90s
    sleep 3
    test "$(kubectl -n shop logs logger -c reader | grep -cx tick)" -ge 2
    ;;
  W12)
    example | kubectl apply -f -
    kubectl -n shop wait job/audit-run --for=condition=Complete --timeout=120s
    kubectl -n shop logs job/audit-run -c reader
    ;;
  W18)
    example | kubectl apply -f -
    kubectl -n shop wait pod/settings --for=condition=Ready --timeout=90s
    ;;
  N27)
    example | kubectl apply -f -
    kubectl -n tools exec probe -- nslookup books.catalog.svc.cluster.local
    ;;
  m16)
    sleep 12
    kubectl -n shop logs checkout -c app --previous > /tmp/previous.log
    grep -F /missing/settings.ini /tmp/previous.log
    ;;
  T10|L3a)
    sleep 12
    kubectl -n shop logs deploy/checkout -c app --previous > "$HOME/previous.log"
    cat "$HOME/previous.log"
    grep -qx config-missing "$HOME/previous.log"
    kubectl -n shop patch deploy checkout --type=json -p '[{"op":"replace","path":"/spec/template/spec/containers/0/command","value":["sleep","7200"]}]'
    kubectl -n shop rollout status deploy/checkout --timeout=150s
    ;;
  L20a)
    kubectl -n shop patch deploy logs --type=json -p '[{"op":"replace","path":"/spec/template/spec/containers/1/volumeMounts/0/name","value":"shared"}]'
    kubectl -n shop rollout status deploy/logs --timeout=150s
    sleep 5
    ;;
  F3)
    kubectl -n shop patch svc front --type=merge -p '{"spec":{"selector":{"app":"web"},"ports":[{"port":80,"targetPort":80}]}}'
    sleep 4
    kubectl -n shop exec probe -- wget -T 4 -qO- http://front/
    ;;
  X23a)
    kubectl -n shop patch deploy api --type=json -p '[{"op":"add","path":"/spec/template/spec/containers/0/startupProbe","value":{"httpGet":{"path":"/started","port":8080},"periodSeconds":5,"failureThreshold":24}}]'
    kubectl -n shop rollout status deploy/api --timeout=300s
    ;;
esac
bash "$lab/verify.sh"

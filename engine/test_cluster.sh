#!/usr/bin/env bash
# CI only. One hosted launcher per disposable two-node cluster.
set -euo pipefail
test "${GITHUB_ACTIONS:-}" = true
test "$(kubectl config current-context)" = kind-p6
test "$(kubectl get nodes -o name | wc -l)" -eq 2
id=$1
case $id in
  T30|T31|T32|T33|S10|S11|S12|S13|W7|W12|W18|m13|m16|N27|X23a|F3|T10|L3a|L20a) ;;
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
  T30)
    kubectl -n ops-blue events --for pod/batch --types=Warning | grep FailedScheduling
    echo 'ops-green batch FailedScheduling' > "$HOME/warning.txt"
    bash "$lab/verify.sh" && exit 1
    echo 'ops-blue batch FailedScheduling' > "$HOME/warning.txt"
    ;;
  T31)
    echo 'ops-green checkout app' > "$HOME/source.txt"
    kubectl -n ops-green logs checkout -c app > "$HOME/trace.log"
    bash "$lab/verify.sh" && exit 1
    kubectl -n ops-green logs checkout -c app --previous | grep '^ERROR id=42 ' > "$HOME/trace.log"
    ;;
  T32)
    cat "$HOME/relay-before.uid" > "$HOME/relay.ids"
    kubectl -n dispatch get pod relay -o jsonpath='{.metadata.uid}{"\n"}' >> "$HOME/relay.ids"
    kubectl -n dispatch logs relay -c app > "$HOME/relay.error"
    bash "$lab/verify.sh" && exit 1
    grep '^ERROR ' "$HOME/relay-before.log" > "$HOME/relay.error"
    ;;
  T33)
    kubectl -n ops-green events --for pod/invoice --types=Warning | grep FailedMount
    echo 'ops-green invoice FailedMount' > "$HOME/mount.txt"
    kubectl -n ops-green create configmap billing --from-literal=mode=prod
    kubectl -n ops-green wait pod/invoice --for=condition=Ready --timeout=180s
    ;;
  S10)
    example | kubectl apply -f -
    kubectl -n vault wait pod/reader --for=condition=Ready --timeout=150s
    kubectl -n vault exec reader -- cat /data/record
    ;;
  S11)
    worker=$(sed -n 's/^hostname=//p' "$HOME/disk.txt")
    disk=$(sed -n 's/^path=//p' "$HOME/disk.txt")
    example | sed "s|WORKER_HOSTNAME|$worker|;s|DISK_PATH|$disk|" | kubectl apply -f -
    kubectl -n vault wait pod/reader --for=condition=Ready --timeout=150s
    kubectl -n vault exec reader -- cat /data/record
    ;;
  S12)
    kubectl -n vault describe pvc archive | grep FailedBinding
    echo FailedBinding > "$HOME/binding.txt"
    test "$(kubectl -n vault get pvc archive -o jsonpath='{.status.phase}')" = Pending
    kubectl -n vault delete pvc archive
    example | kubectl apply -f -
    kubectl -n vault wait pvc/archive --for=jsonpath='{.status.phase}'=Bound --timeout=90s
    ;;
  S13)
    kubectl get sc cka-session
    example | kubectl apply -f -
    kubectl -n vault wait pod/reader --for=condition=Ready --timeout=120s
    kubectl -n vault exec reader -- cat /data/receipt > "$HOME/receipt.txt"
    ;;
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

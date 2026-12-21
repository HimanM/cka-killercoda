#!/usr/bin/env bash
# Run only on disposable CI workers. Use the public startup and Check scripts.
set -euo pipefail
test "${GITHUB_ACTIONS:-}" = true
id=$1
lab=$(awk -v id="[$id]" 'index($2,id"(")==1 {print $2}' CATALOG.md | cut -d '(' -f2 | sed 's|/task.md).*||')
test -s "$lab/background.sh"
if [[ $id != A35 ]]; then
  test "$(kubectl config current-context)" = kind-p6
  kubectl wait node --all --for=condition=Ready --timeout=120s
  test "$(kubectl get nodes -o name | wc -l)" -eq 2
else
  ! docker inspect exam-control-plane >/dev/null 2>&1 || exit 1
fi
mkdir -p "$HOME"
sed 's|^git clone .*|cp -R . "$HOME/cka-killercoda"|' "$lab/background.sh" > "$HOME/launch.sh"
bash "$HOME/launch.sh" </dev/null
test -s "$HOME/.cka-start/question"
test -e "$HOME/.cka-start/ready"
reject() {
  if bash "$lab/verify.sh"; then echo 'Incomplete attempt passed'; exit 1; fi
}
reject
# Read only fenced manifests. Keep all test commands independent of the answer text.
example() {
  python3 - "$id" "${1:-1}" <<'PY'
import json,sys
s=json.load(open('engine/answers/help.json'))[sys.argv[1]]['solution']
print(s.split("```yaml\n")[int(sys.argv[2])].split("\n```",1)[0])
PY
}
k() { kubectl -n studio "$@"; }
v() { kubectl -n vault "$@"; }
case "$id" in
  F12)
    kubectl config current-context | tr -d '\n' > ~/memory.txt
    sort -k4,4nr -k1,1 ~/nodes.top | head -1 | awk '{print "," $1}' >> ~/memory.txt
    reject
    sort -k3,3nr -k1,1 -k2,2 ~/pods.top | head -1 | awk '{print $2 "," $1}' > ~/cpu.txt
    ;;
  F13)
    k get pod shop -o jsonpath='{.metadata.labels.application}' > ~/app.txt
    reject
    k get svc shop -o jsonpath='{.spec.ports[0].targetPort}' > ~/port.txt
    ;;
  F14)
    k logs events > ~/all.log
    grep -E '^(INFO|ERROR) ' ~/all.log > ~/alerts.log
    reject
    grep '^ERROR ' ~/all.log > ~/errors.log
    ;;
  F15)
    k expose deploy web --port=80 --target-port=8080
    reject
    echo IP_ADDRESS > ~/ips.txt
    k get pods -l app=web --no-headers -o custom-columns=IP:.status.podIP | sort -V >> ~/ips.txt
    ;;
  A33)
    k create sa reviewer
    kubectl -n review create role catalog --verb=get,list --resource=pods,services
    reject
    kubectl -n review create rolebinding catalog --role=catalog --serviceaccount=studio:reviewer
    ;;
  A34)
    kubectl patch clusterrole cka-inventory --type=merge -p '{"rules":[{"apiGroups":["apps"],"resources":["deployments"],"verbs":["get","list","watch"]}]}'
    ;;
  A35)
    source ~/fault/env
    test "$(kubectl config current-context)" = kind-exam
    docker exec -i exam-control-plane bash -eu <<'UPGRADE'
export KUBECONFIG=/etc/kubernetes/admin.conf
install -m 755 /root/kubeadm.next /usr/bin/kubeadm
kubeadm upgrade plan v1.37.1
kubeadm upgrade apply v1.37.1 --ignore-preflight-errors=SystemVerification -y
kubectl drain exam-control-plane --ignore-daemonsets --delete-emptydir-data --force --timeout=180s
systemctl stop kubelet
install -m 755 /root/kubelet.next /usr/bin/kubelet
install -m 755 /root/kubectl.next /usr/bin/kubectl
systemctl daemon-reload
systemctl start kubelet
kubectl wait node/exam-control-plane --for=jsonpath='{.status.nodeInfo.kubeletVersion}'=v1.37.1 --timeout=180s
kubectl uncordon exam-control-plane
UPGRADE
    kubectl wait node --all --for=condition=Ready --timeout=180s
    ;;
  W27)
    k patch deploy report --type=json -p '[{"op":"replace","path":"/spec/template/spec/containers/0/env/0/valueFrom/configMapKeyRef/name","value":"settings"},{"op":"replace","path":"/spec/template/spec/containers/0/env/1/valueFrom/secretKeyRef","value":{"name":"login","key":"password"}}]'
    k rollout status deploy/report --timeout=150s
    ;;
  W28)
    kubectl create ns dispatch
    sed -i 's/250m/50m/;s/256Mi/64Mi/;s/latets/1.27/' ~/queue.yaml
    kubectl apply -f ~/queue.yaml
    kubectl -n dispatch rollout status deploy/queue --timeout=150s
    ;;
  W29)
    sed -i 's/cmd:/command:/;s/socket: {port: 80}/port: 80/' ~/health.yaml
    kubectl apply --validate=strict -f ~/health.yaml
    k wait pod/health --for=condition=Ready --timeout=120s
    ;;
  W30|S16|S17)
    ns=vault; name=reader
    if [[ $id == W30 ]]; then ns=studio; name=tail; fi
    kubectl -n "$ns" get pod "$name" -o json | python3 -c '
import sys,json
p=json.load(sys.stdin)
p.pop("status",None)
p["metadata"]={k:p["metadata"][k] for k in ("name","namespace","labels")}
s=p["spec"]
s.pop("nodeName",None)
if sys.argv[1]=="W30":s["containers"][0]["command"][0]="/bin/sh"
if sys.argv[1]=="S16":
    s["tolerations"]=[dict(key="node-role.kubernetes.io/control-plane",operator="Exists",effect="NoSchedule")]
    s["containers"].append(dict(name="audit",image="busybox:1.36",command=["sleep","3600"],volumeMounts=[dict(name="files",mountPath="/data",readOnly=True)]))
if sys.argv[1]=="S17":s["volumes"][0]["persistentVolumeClaim"]["claimName"]="backup"
print(json.dumps(p))' "$id" > ~/pod.json
    kubectl -n "$ns" delete pod "$name"
    if [[ $id == S17 ]]; then
      v delete pvc backup
      example | kubectl apply -f -
      reject
    fi
    kubectl apply -f ~/pod.json
    kubectl -n "$ns" wait pod/"$name" --for=condition=Ready --timeout=120s
    ;;
  W31)
    umask 077
    k get deploy report -o jsonpath='{.spec.template.spec.containers[0].env[0].value}' > ~/host
    k get deploy report -o jsonpath='{.spec.template.spec.containers[0].env[1].value}' > ~/pass
    k create secret generic login --from-file=DB_HOST="$HOME/host" --from-file=DB_PASS="$HOME/pass"
    k set env deploy/report --from=secret/login
    k rollout status deploy/report --timeout=150s
    reject
    k get secret login -o jsonpath='{.data.DB_PASS}' | base64 -d > ~/password.txt
    ;;
  W32)
    k rollout history deploy/site --revision=2 | grep nginx:1.28
    echo '3,nginx:1.28' > ~/history.txt
    k rollout undo deploy/site --to-revision=2
    k rollout status deploy/site --timeout=150s
    reject
    k scale deploy/site --replicas=3
    k rollout status deploy/site --timeout=150s
    ;;
  W33)
    k label pod beacon app=beacon
    k patch cronjob pulse --type=json -p '[{"op":"replace","path":"/spec/schedule","value":"* * * * *"},{"op":"replace","path":"/spec/jobTemplate/spec/template/spec/containers/0/command","value":["sh","-c","wget -T 3 -qO- http://beacon"]}]'
    reject
    sleep 4
    k create job confirm --from=cronjob/pulse
    k wait job/confirm --for=condition=Complete --timeout=120s
    ;;
  W34)
    k delete pod banner
    example | kubectl apply -f -
    k wait pod/banner --for=condition=Ready --timeout=120s
    ;;
  W35)
    k scale deploy/cache --replicas=3
    k rollout status deploy/cache --timeout=150s
    k patch deploy cache --type=merge -p '{"spec":{"strategy":{"type":"RollingUpdate","rollingUpdate":{"maxSurge":"50%","maxUnavailable":"25%"}}}}'
    reject
    k set image deploy/cache app=nginx:1.28
    k rollout status deploy/cache --timeout=150s
    ;;
  D22)
    k patch ds agent --type=merge -p '{"spec":{"template":{"spec":{"tolerations":[{"key":"node-role.kubernetes.io/control-plane","operator":"Exists","effect":"NoSchedule"}]}}}}'
    k rollout status ds/agent --timeout=150s
    ;;
  D23)
    k patch deploy index --type=json -p '[{"op":"replace","path":"/spec/template/spec/affinity/nodeAffinity/requiredDuringSchedulingIgnoredDuringExecution/nodeSelectorTerms/0/matchExpressions/0/values/0","value":"p6-worker"}]'
    k rollout status deploy/index --timeout=150s
    ;;
  N29)
    k label pod front app=front
    reject
    kubectl -n studio port-forward svc/front 18080:80 &
    pf=$!
    curl --retry 10 --retry-connrefused --retry-delay 1 -fsS http://127.0.0.1:18080/ > ~/front.txt
    kill "$pf"
    # A shortcut that edits the original Service should not earn credit.
    k patch svc front --type=merge -p '{"spec":{"sessionAffinity":"ClientIP"}}'
    reject
    k patch svc front --type=merge -p '{"spec":{"sessionAffinity":"None","sessionAffinityConfig":null}}'
    ;;
  N30)
    k expose pod web --port=80 --target-port=8080
    k create deploy dns --image=busybox:1.36 --replicas=2 --dry-run=client -o yaml -- sleep 3600 | sed 's/name: busybox/name: tools/' | k apply -f -
    example | kubectl apply -f -
    k rollout status deploy/dns --timeout=150s
    k wait pod -l app=lookup --for=condition=Ready --timeout=120s
    k exec "$(k get pods -l app=lookup -o name | head -1)" -- nslookup web.studio.svc.cluster.local > ~/lookup.txt
    reject
    k exec deploy/dns -- nslookup kubernetes.default.svc.cluster.local > ~/dns.txt
    ;;
  S14)
    example | kubectl apply -f -
    example 2 | sed "s/WORKER/$(cat ~/worker.txt)/" | kubectl apply -f -
    v wait pod/reader --for=condition=Ready --timeout=120s
    reject
    v cp ~/value.txt reader:/data/record
    ;;
  S15)
    v patch pvc data --type=merge -p '{"spec":{"resources":{"requests":{"storage":"64Mi"}}}}'
    v wait pvc/data --for=jsonpath='{.status.capacity.storage}'=64Mi --timeout=180s
    reject
    v get pvc data -o yaml
    kubectl get pv
    v exec reader -- cat /data/record > ~/record.txt
    ;;
  *) exit 2 ;;
esac
bash "$lab/verify.sh"

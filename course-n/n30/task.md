In namespace `studio`, configure Service exposure and compare DNS resolution from two controllers:
- Expose Pod `web` in namespace `studio` as `ClusterIP` Service `web` on port `80` with `targetPort` `8080`.
- Create standalone `ReplicaSet` `lookup` in namespace `studio` with `2` replicas, label `app=lookup`, and container `tools` using image `busybox:1.36` sleeping `3600` seconds.
- Create `Deployment` `dns` in namespace `studio` with `2` replicas, label `app=dns`, and container `tools` using image `busybox:1.36` sleeping `3600` seconds.
- From a Pod in `ReplicaSet` `lookup`, run a DNS lookup for `web.studio.svc.cluster.local` and save the output to `~/lookup.txt`.
- From a Pod in `Deployment` `dns`, run a DNS lookup for `kubernetes.default.svc.cluster.local` and save the output to `~/dns.txt`.

Select **Check** when finished.

<details><summary>Tip</summary>

Use disjoint selectors. A Deployment creates its own ReplicaSet and should never adopt your standalone test Pods.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

A DNS client needs the correct search target and a functioning resolver. Check the answer against the corresponding Service IP and distinguish it from the DNS server address.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **replicaset**. Choose [ReplicaSet](https://kubernetes.io/docs/concepts/workloads/controllers/replicaset/), then use Ctrl+F for `matchLabels`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

**01   Build both clients**

```bash
kubectl -n studio expose pod web --port=80 --target-port=8080
kubectl -n studio create deploy dns --image=busybox:1.36 \
  --replicas=2 --dry-run=client -o yaml -- sleep 3600 > dns.yaml
vi dns.yaml
```{{copy}}

In dns.yaml set the container name to tools. Keep app=dns in its selector and template. Define the second controller directly.

**lookup.yaml**

```yaml
apiVersion: apps/v1
kind: ReplicaSet
metadata: {name: lookup, namespace: studio}
spec:
  replicas: 2
  selector:
    matchLabels: {app: lookup}
  template:
    metadata:
      labels: {app: lookup}
    spec:
      containers:
        - name: tools
          image: busybox:1.36
          command: [sleep, "3600"]
```{{copy}}

```bash
kubectl apply -f dns.yaml -f lookup.yaml
kubectl -n studio get deploy,rs,pods
```{{copy}}

**02   Collect the original DNS answers**

```bash
kubectl -n studio rollout status deploy/dns
kubectl -n studio wait pods -l app=lookup \
  --for=condition=Ready --timeout=90s
kubectl -n studio get pods -l app=lookup
```{{copy}}

Replace LOOKUP_POD with one of the listed Pod names. Using the explicit name confirms which controller produced that client.

```bash
kubectl -n studio exec LOOKUP_POD -- \
  nslookup web.studio.svc.cluster.local > ~/lookup.txt
kubectl -n studio exec deploy/dns -- \
  nslookup kubernetes.default.svc.cluster.local > ~/dns.txt
cat ~/lookup.txt ~/dns.txt
kubectl -n studio get svc web
kubectl -n default get svc kubernetes
```{{copy}}

Each lookup includes the resolver address and the requested answer. The resolver is usually shared. The backend Service IP and the API Service IP must differ. Saving the command output on the host keeps it available when a client is replaced.

**03   Check ownership if replica counts differ**

```bash
kubectl -n studio describe rs lookup
kubectl -n studio get pods --show-labels
```{{copy}}

A ReplicaSet requires a selector matching its Pod template. Look for four client Pods across two nonoverlapping labels. An additional ReplicaSet owned by dns is expected.

</details>

Terminal help: startexam help N30

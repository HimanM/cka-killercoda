## S6 · One claim for each stable replica

### Create a two-replica StatefulSet data/ledger and its headless Service ledger. Use app=ledger for both selectors. Expose port 80 as http.

Run nginx:1.27 in container server. Each replica needs a separate 2Gi ReadWriteOnce claim from template files, class fast, mounted at /data. Only the definitions are graded.

Select **Check** or run `verifyexam S6`.

<details><summary>Tip</summary>

Expect files-ledger-0 and files-ledger-1. If replica 1 never appears, check replica 0 first. The default OrderedReady policy waits for earlier replicas. Check claim retention before scaling or deleting.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Start from the identity that must survive replacement. Stable ordinals need a governing Service and per-replica disk identity requires a claim template. Verify distinct claim names before assuming replicas have independent data.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **StatefulSets**. Choose [StatefulSets](https://kubernetes.io/docs/concepts/workloads/controllers/statefulset/), then use Ctrl+F for `volumeClaimTemplates`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

**ledger.yaml**

```yaml
apiVersion: v1
kind: Service
metadata: {name: ledger, namespace: data}
spec:
  clusterIP: None
  selector: {app: ledger}
  ports:
    - {name: http, port: 80}
---
apiVersion: apps/v1
kind: StatefulSet
metadata: {name: ledger, namespace: data}
spec:
  serviceName: ledger
  replicas: 2
  selector:
    matchLabels: {app: ledger}
  template:
    metadata:
      labels: {app: ledger}
    spec:
      containers:
        - name: server
          image: nginx:1.27
          volumeMounts:
            - {name: files, mountPath: /data}
  volumeClaimTemplates:
    - metadata:
        name: files
      spec:
        storageClassName: fast
        accessModes:
          - ReadWriteOnce
        resources:
          requests: {storage: 2Gi}
```{{copy}}

**Check identity and binding**

```bash
kubectl apply -f ledger.yaml
kubectl -n data get statefulset,pods,pvc
kubectl -n data describe pod ledger-0
```{{copy}}

Expect files-ledger-0 and files-ledger-1. If replica 1 never appears, check replica 0 first. The default OrderedReady policy waits for earlier replicas. Check claim retention before scaling or deleting.

</details>

Terminal help: `startexam help S6`

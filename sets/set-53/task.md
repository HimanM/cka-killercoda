Create Deployment `payments` in namespace `shop` with `2` replicas labeled `app=payments`. Use required Pod anti-affinity on `kubernetes.io/hostname` so two `payments` Pods never share a host, even if a replica stays `Pending`.

Use Deployment `payments`, label `app=payments`, and topology key `kubernetes.io/hostname`.

Select **Check** when finished.

<details><summary>Tip</summary>

When the task says never, do not change required to preferred just to make the screen green. Additional eligible capacity is the remedy. Matching the Pod template’s labels is essential.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Count distinct eligible hostname values and inspect rules on already scheduled Pods. Required anti-affinity can reject an incoming Pod on behalf of a resident. Use FailedScheduling events to confirm that constraint.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **assigning pods to nodes**. Choose [Assigning Pods to Nodes](https://kubernetes.io/docs/concepts/scheduling-eviction/assign-pod-node/), then use Ctrl+F for `anti-affinity`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

**payments.yaml**

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: payments
  namespace: shop
spec:
  replicas: 2
  selector:
    matchLabels:
      app: payments
  template:
    metadata:
      labels:
        app: payments
    spec:
      affinity:
        podAntiAffinity:
          requiredDuringSchedulingIgnoredDuringExecution:
            - labelSelector:
                matchLabels:
                  app: payments
              topologyKey: kubernetes.io/hostname
      containers:
        - name: payments
          image: nginx:1.27
```{{copy}}

**Expected results with one and two eligible workers**

```bash
kubectl apply -f payments.yaml
kubectl -n shop get pods -l app=payments -o wide
kubectl -n shop describe pods -l app=payments
```{{copy}}

With two eligible workers, the Pods should occupy distinct hosts. With one eligible worker, expect one assigned and one Pending. Compare the unassigned Pod’s events with node taints and affinity labels. The Deployment remains at one available replica even if that worker has spare CPU.

When the task says never, do not change required to preferred just to make the screen green. Additional eligible capacity is the remedy. Matching the Pod template’s labels is essential.

</details>

Terminal help: startexam help D6

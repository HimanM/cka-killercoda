## W11 · Deployment, DaemonSet or StatefulSet

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

A log agent must run on every eligible Linux node. A separate database needs a stable per-replica identity and separate claims. Choose a controller for each and explain the difference from a Deployment.

**Question**

Controller for per-node placement, then controller for stable replicas

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/W11.answer`

Select **Check** after solving. For details run `verifyexam W11`. Read the prompt again with `cat ~/W11.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Adding replicas to a Deployment cannot guarantee exactly one Pod on each node. Choose a controller whose reconciliation rule matches the intended outcome.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Start from the identity that must survive replacement. Stable ordinals need a governing Service and per-replica disk identity requires a claim template. Verify distinct claim names before assuming replicas have independent data.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **StatefulSets**. Choose [StatefulSets](https://kubernetes.io/docs/concepts/workloads/controllers/statefulset/), then use Ctrl+F for `volumeClaimTemplates`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/W11.answer`

```plain
DaemonSet StatefulSet
```{{copy}}

**Solution for the log agent**

This minimal lab container sleeps so you can inspect the DaemonSet placement. Substitute the assigned agent image and command for real monitoring.

**node-agent.yaml**

```yaml
apiVersion: apps/v1
kind: DaemonSet
metadata:
  name: node-agent
  namespace: ops
spec:
  selector:
    matchLabels:
      app: node-agent
  template:
    metadata:
      labels:
        app: node-agent
    spec:
      nodeSelector:
        kubernetes.io/os: linux
      containers:
        - name: agent
          image: busybox:1.36
          command: ["sleep", "86400"]
```{{copy}}

**Verify eligibility**

```bash
kubectl apply -f node-agent.yaml
kubectl -n ops get daemonset node-agent -o wide
kubectl -n ops get pods -l app=node-agent -o wide
kubectl get nodes -L kubernetes.io/os
```{{copy}}

Compare desired, current and ready counts. An unhandled custom taint can exclude a worker. Avoid adding a broad toleration to a node agent unless the task actually requires that coverage.

**Solution for the database**

Use a StatefulSet with a governing headless Service and a volumeClaimTemplates entry. S6 shows the full example. A Deployment instead maintains interchangeable replicas through ReplicaSets.

Adding replicas to a Deployment cannot guarantee exactly one Pod on each node. Choose a controller whose reconciliation rule matches the intended outcome.

</details>

Terminal help: `startexam help W11`

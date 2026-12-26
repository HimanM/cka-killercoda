Deployment `index` in namespace `studio` must run on the worker node. Update its existing required `kubernetes.io/hostname` node affinity rule in place with a single `In` expression matching the current worker's `kubernetes.io/hostname` label.
- Do not modify node labels, remove the hard rule, or set `nodeName`.

Select **Check** when finished.

<details><summary>Tip</summary>

Node object names and hostname label values can differ. Read the label on the eligible worker.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

A required expression is a scheduling filter. More CPU cannot make a retired hostname match. Use events to distinguish an unsatisfied rule from a resource shortage.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **assigning pods to nodes**. Choose [Assigning Pods to Nodes](https://kubernetes.io/docs/concepts/scheduling-eviction/assign-pod-node/), then use Ctrl+F for `nodeSelectorTerms`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

**01   Compare the condition with the labels**

```bash
kubectl -n studio describe pods -l app=index
kubectl -n studio get deployment index -o yaml
kubectl get nodes -L kubernetes.io/hostname
kubectl -n studio edit deployment index
```{{copy}}

Find the required terms in the Pod template. Replace retired with the worker label from the last column. Keep a single expression and its operator.

**Subtree under spec.template.spec**

```yaml
affinity:
  nodeAffinity:
    requiredDuringSchedulingIgnoredDuringExecution:
      nodeSelectorTerms:
        - matchExpressions:
            - key: kubernetes.io/hostname
              operator: In
              values: [WORKER_HOSTNAME]
```{{copy}}

**02   Verify the new Pod**

```bash
kubectl -n studio rollout status deployment/index
kubectl -n studio get pods -l app=index -o wide
```{{copy}}

Editing the Deployment replaces the Pending replica. Check the current Pod name before interpreting old scheduling warnings. The worker should now be assigned without bypassing the scheduler.

</details>

Terminal help: startexam help D23

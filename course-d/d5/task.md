A Pod labeled `role=cache` runs in namespace `shop`. Create Pod `near-cache` in namespace `shop` using required Pod affinity (`kubernetes.io/hostname`) so it runs on the same host as a matching `role=cache` Pod without hard-coding a node name.

Pod `cache` in namespace `shop` is already prepared; name the new Pod `near-cache`.

Select **Check** when finished.

<details><summary>Tip</summary>

A required dependency on a different Pod type can block the first client forever if no anchor exists. Check namespace, label spelling, node assignment and topology labels before relaxing the rule.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Find the resident dependency and its labels before writing the rule. The selector matches a Pod. topologyKey then maps its assigned node into a domain. Compare both Pod placements after rollout.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **assigning pods to nodes**. Choose [Assigning Pods to Nodes](https://kubernetes.io/docs/concepts/scheduling-eviction/assign-pod-node/), then use Ctrl+F for `podAffinity`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

**Locate the anchor**

```bash
kubectl -n shop get pods -l role=cache -o wide
kubectl get nodes -L kubernetes.io/hostname
```{{copy}}

**near-cache.yaml**

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: near-cache
  namespace: shop
spec:
  affinity:
    podAffinity:
      requiredDuringSchedulingIgnoredDuringExecution:
        - labelSelector:
            matchLabels:
              role: cache
          topologyKey: kubernetes.io/hostname
  containers:
    - name: client
      image: busybox:1.36
      command: ["sleep", "3600"]
```{{copy}}

**Check the result**

```bash
kubectl apply -f near-cache.yaml
kubectl -n shop get pods -l role=cache -o wide
kubectl -n shop get pod near-cache -o wide
kubectl -n shop describe pod near-cache
```{{copy}}

The selector finds Pods. The topology key is read from the node that hosts each match. The incoming Pod needs one of those hostname values. Without an explicit namespace list or namespaceSelector, the term considers the incoming Pod’s namespace.

**If the cache lives in data**

Add namespaces with a list containing data beside labelSelector and topologyKey. For same zone rather than same host, use topology.kubernetes.io/zone and confirm the participating nodes carry that label.

A required dependency on a different Pod type can block the first client forever if no anchor exists. Check namespace, label spelling, node assignment and topology labels before relaxing the rule.

</details>

Terminal help: startexam help D5

## D5 · Pod affinity for a nearby dependency

A cache Pod in shop has role=cache. A new client must run on the same physical host as a matching cache. Do not hard-code the host. There may be several cache Pods.

The cache is prepared. Name the client near-cache.

Select **Check** after solving. For details run `verifyexam D5`. Read the prompt again with `cat ~/D5.txt`. Verify runtime behavior separately.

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

Terminal help: `startexam help D5`

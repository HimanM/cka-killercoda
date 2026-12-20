## J5 · Flannel and NetworkPolicy enforcement

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

A deny policy was accepted. An unauthorized client still gets HTTP 200. You see Flannel on each node. Decide whether the fault is a selector, another policy or missing enforcement.

**Question**

Does standalone Flannel enforce standard NetworkPolicy? Reply yes or no

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/J5.answer`

Select **Check** after solving. For details run `verifyexam J5`. Read the prompt again with `cat ~/J5.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

A DaemonSet listing can miss a policy controller inside another Pod or distribution. Inspect all container images and test fresh connections. Finding the word Flannel alone cannot settle the question.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Prove both clients can reach the same live Pod IP before isolation. Repeat both tests afterward. Flannel by itself supplies connectivity without policy enforcement. Check for a policy engine and provider-specific denies.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **network policies**. Choose [Network Policies](https://kubernetes.io/docs/concepts/services-networking/network-policies/), then use Ctrl+F for `Prerequisites`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/J5.answer`

```plain
no
```{{copy}}

**What Flannel actually does**

Flannel transports Pod traffic between hosts. The flanneld process does not enforce Kubernetes NetworkPolicy by itself. The Flannel Helm chart can add the Kubernetes SIGs network policy controller with netpol.enabled. Other installations pair networking with a separate policy engine.

```bash
alias k=kubectl
k get ds -A
k get pod -A \
  -o custom-columns='POD:.metadata.name,IMAGES:.spec.containers[*].image'
helm list -A
```{{copy}}

If Helm installed the chart, check the actual release and namespace. The chart values examined for this edition set netpol.enabled to false by default. Confirm that any expected controller is running on the affected node.

```bash
helm get values flannel -n kube-flannel --all | grep -A5 netpol
k -n shop get pods --show-labels
k -n shop get networkpolicies.networking.k8s.io -o yaml
```{{copy}}

**Three outcomes**

Observation · Answer  

Target selector misses · Correct spec.podSelector in the server namespace. Verify it matches the live template labels.  

A broad allow also matches · Kubernetes adds allowed traffic across applicable policies. Fix the excessive allow when authorized. A new deny-all does not cancel it.  

No enforcement engine · Keep the requested object. Record the missing capability and run J13 to demonstrate the gap. Install a provider only if explicitly assigned.  

A DaemonSet listing can miss a policy controller inside another Pod or distribution. Inspect all container images and test fresh connections. Finding the word Flannel alone cannot settle the question.

**Read the destination selector and allowed source together**

Illustrative excerpt only. Read these fields in your own output. Do not apply this example.

```yaml
spec:
  podSelector:
    matchLabels:
      app: api
  ingress:
    - from:
        - namespaceSelector:
            matchLabels:
              kubernetes.io/metadata.name: tools
```

</details>

Terminal help: `startexam help J5`

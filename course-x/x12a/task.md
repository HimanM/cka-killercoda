**Written checkpoint.** No cluster resources are provisioned.

A new Calico cluster has a healthy operator Deployment, but no network agent starts. The supplied bundle contains a CRD file, the operator, and `custom-resources.yaml`. Identify the missing installation resource.

### Question

Name the Tigera custom resource kind and its standard instance name for installation

Write only the requested values in order, separated by spaces with exact capitalization, and save them to `~/X12a.answer`.

Select **Check** when finished.

<details><summary>Tip</summary>

CRI manages containers, CNI sets up Pod networking and CSI connects storage. Read the failing operation in the event before selecting a component.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Read FailedCreatePodSandBox for the exact plugin and operation. Compare the affected node’s configuration and allocation range with a working node. Preserve live allocations and test a fresh sandbox after repair.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **network plugins**. Choose [Network Plugins](https://kubernetes.io/docs/concepts/extend-kubernetes/compute-storage-net/network-plugins/), then use Ctrl+F for `CNI`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/X12a.answer`

```plain
Installation default
```{{copy}}

**Verify the desired installation**

```bash
alias k=kubectl
k get crd installations.operator.tigera.io
k get installations.operator.tigera.io
k get tigerastatus
k -n tigera-operator get deploy
k -n kube-system get cm kubeadm-config -o yaml
```{{copy}}

If the CRDs are Established and no Installation exists, inspect the supplied resources for the correct pool, dataplane and cluster compatibility. On the designated fresh lab only, apply the reviewed configuration.

```bash
alias k=kubectl
k apply --dry-run=server -f custom-resources.yaml
k apply -f custom-resources.yaml
k get tigerastatus
k -n calico-system get pods -o wide
```{{copy}}

**Read node networking evidence alongside CNI logs**

Illustrative excerpt only. Read these fields in your own output. Do not apply this example.

```yaml
spec:
  podCIDR: 10.244.1.0/24
status:
  conditions:
    - type: Ready
      status: "False"
      reason: KubeletNotReady
```

</details>

Terminal help: startexam help X12a

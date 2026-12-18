## X12a · CNI, CRI or CSI on the same node?

A   A new Calico cluster has a healthy operator Deployment. No network agent starts. The supplied bundle contains a CRD file, the operator and a separate custom-resources.yaml. Find the missing stage.

**Written exercise.** Plan the repair without changing this host. Answer the checkpoint below.

Name the Tigera custom resource kind and its standard instance name for installation

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/X12a.answer`

Select **Check** after solving. For details run `verifyexam X12a`. Read the prompt again with `cat ~/X12a.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

CRI manages containers, CNI sets up Pod networking and CSI connects storage. Read the failing operation in the event before selecting a component.

</details>

<details><summary>Solution and commands</summary>

Save this line in `~/X12a.answer`

```plain
Installation default
```{{copy}}

**Answer A   Verify the desired installation**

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

</details>

Terminal help: `startexam help X12a`

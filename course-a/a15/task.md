## A15 · Repair discovery after partial bootstrap

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

The API is Ready after a repair. A fresh worker receives Forbidden while reading kube-public/cluster-info. This lab intentionally uses standard kubeadm token discovery. Find the missing step without resetting the worker.

**Question**

Namespace and ConfigMap required for public bootstrap discovery

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/A15.answer`

Select **Check** after solving. For details run `verifyexam A15`. Read the prompt again with `cat ~/A15.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

For intentionally restricted discovery, use a trusted discovery file or the assigned workflow. Avoid opening anonymous access cluster-wide. A bad endpoint, expired token and missing permission need different repairs.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Compare the advertised endpoint, bootstrap token lifetime and CA pin. An obsolete URL fails before authentication. Confirm discovery and kubelet registration separately before attempting another join.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **kubeadm join**. Choose [kubeadm join](https://kubernetes.io/docs/reference/setup-tools/kubeadm/kubeadm-join/), then use Ctrl+F for `discovery`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/A15.answer`

```plain
kube-public cluster-info
```{{copy}}

**Test the actual operation**

```bash
sudo -i
export KUBECONFIG=/etc/kubernetes/admin.conf
kubectl -n kube-public get cm cluster-info
kubectl -n kube-public get role,rolebinding
kubectl --as=system:anonymous --as-group=system:unauthenticated \
  get --raw=/api/v1/namespaces/kube-public/configmaps/cluster-info
kubeadm token list
```{{copy}}

The raw GET skips client discovery, so the result reflects this object’s access check. A denied self-review can obscure the actual permission. Impersonation does not test how the API authenticates anonymous connections.

**Repair only the intended bootstrap stage**

```bash
kubeadm config validate --config /root/original.yaml
kubeadm init phase bootstrap-token --config /root/original.yaml --dry-run
```{{copy}}

If the standard bootstrap artifacts are missing, review the dry run and the generated credentials. On the authorized control plane, reconcile that phase, then test discovery again.

```bash
kubeadm init phase bootstrap-token \
  --config /root/original.yaml --skip-token-print
kubectl --as=system:anonymous --as-group=system:unauthenticated \
  get --raw=/api/v1/namespaces/kube-public/configmaps/cluster-info
kubeadm token create --ttl 15m --print-join-command
```{{copy}}

Use the printed command privately on the prepared worker. The phase may create its own token. Inventory any extra tokens and follow the lab credential lifecycle. Verify the CA pin, signed discovery data, worker CSR and final node Ready condition.

For intentionally restricted discovery, use a trusted discovery file or the assigned workflow. Avoid opening anonymous access cluster-wide. A bad endpoint, expired token and missing permission need different repairs.

**Compare the join endpoint with the advertised address**

Illustrative excerpt only. Read these fields in your own output. Do not apply this example.

```yaml
kind: JoinConfiguration
apiVersion: kubeadm.k8s.io/v1beta4
discovery:
  bootstrapToken:
    apiServerEndpoint: api.lab:6443
```

</details>

Terminal help: `startexam help A15`

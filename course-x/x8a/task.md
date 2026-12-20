## X8a · Replace a join token or a stale address

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

A   A prepared worker needs a fresh short-lived join command. The previous token expired. Preserve the current discovery CA verification.

**Question**

Give the kubeadm token create flag to emit a complete join command

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/X8a.answer`

Select **Check** after solving. For details run `verifyexam X8a`. Read the prompt again with `cat ~/X8a.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

A reachable IP is insufficient when the TLS identity or CA pin is wrong. Never disable discovery verification as a shortcut around an endpoint mismatch.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Compare the advertised endpoint, bootstrap token lifetime and CA pin. An obsolete URL fails before authentication. Confirm discovery and kubelet registration separately before attempting another join.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **kubeadm join**. Choose [kubeadm join](https://kubernetes.io/docs/reference/setup-tools/kubeadm/kubeadm-join/), then use Ctrl+F for `discovery`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/X8a.answer`

```plain
--print-join-command
```{{copy}}

**Answer A   Issue and verify**

```bash
sudo kubeadm token list
sudo kubeadm token create --ttl 10m --print-join-command
```{{copy}}

Transfer the command privately and run it with the required privileges on the assigned worker. On the control plane check the Node and any pending CSR. Do not paste a token into a practice report.

```bash
kubectl get csr
kubectl get nodes -o wide
kubectl -n kube-node-lease get lease w3 -o yaml
```{{copy}}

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

Terminal help: `startexam help X8a`

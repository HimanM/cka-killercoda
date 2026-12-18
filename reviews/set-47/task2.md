## X8a · Replace a join token or a stale address

A   A prepared worker needs a fresh short-lived join command. The previous token expired. Preserve the current discovery CA verification.

**Written exercise.** Plan the repair without changing this host. Answer the checkpoint below.

Give the kubeadm token create flag to emit a complete join command

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/X8a.answer`

Select **Check** after solving. For details run `verifyexam X8a`. Read the prompt again with `cat ~/X8a.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

A reachable IP is insufficient when the TLS identity or CA pin is wrong. Never disable discovery verification as a shortcut around an endpoint mismatch.

</details>

<details><summary>Solution and commands</summary>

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

</details>

Terminal help: `startexam help X8a`

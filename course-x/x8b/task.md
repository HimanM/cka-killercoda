## X8b · Replace a join token or a stale address

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

B   The token is valid. Discovery tries an old load-balancer address. Find whether the stale value is in the command, published data or local client configuration.

**Question**

Name the public discovery namespace and its ConfigMap

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/X8b.answer`

Select **Check** after solving. For details run `verifyexam X8b`. Read the prompt again with `cat ~/X8b.txt`. Verify runtime behavior separately.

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

Save this line in `~/X8b.answer`

```plain
kube-public cluster-info
```{{copy}}

**Answer B   Compare three independent values**

```bash
kubectl -n kube-public get cm cluster-info \
  -o jsonpath='{.data.kubeconfig}' | grep 'server:'
kubectl -n kube-system get cm kubeadm-config \
  -o jsonpath='{.data.ClusterConfiguration}' | grep controlPlaneEndpoint
kubectl config view --minify | grep 'server:'
```{{copy}}

Compare those values with the command and the intended stable endpoint. If only the command is stale, obtain a corrected command from the healthy control plane. If the discovery record is stale, reconcile the intended endpoint, certificate SANs and published discovery through the cluster’s bootstrap procedure.

A reachable IP is insufficient when the TLS identity or CA pin is wrong. Never disable discovery verification as a shortcut around an endpoint mismatch.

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

Terminal help: `startexam help X8b`

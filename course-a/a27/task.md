## A27 · A join reaches an obsolete API endpoint

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

After restoring the database, anonymous discovery works. A new worker still receives an old endpoint. Verify what kubeadm publishes before issuing any more join commands. This lab requires standard signed token discovery.

**Question**

Discovery ConfigMap followed by its kubeconfig data key

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/A27.answer`

Select **Check** after solving. For details run `verifyexam A27`. Read the prompt again with `cat ~/A27.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Kubeadm v1.37 creates or updates this ConfigMap using the administrative cluster entry. Recheck the server, CA and jws-kubeconfig key for the live token ID. A certificate fingerprint and the join command’s public-key hash measure different bytes.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Compare the advertised endpoint, bootstrap token lifetime and CA pin. An obsolete URL fails before authentication. Confirm discovery and kubelet registration separately before attempting another join.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **kubeadm join**. Choose [kubeadm join](https://kubernetes.io/docs/reference/setup-tools/kubeadm/kubeadm-join/), then use Ctrl+F for `discovery`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/A27.answer`

```plain
cluster-info kubeconfig
```{{copy}}

**01   Read the published data on the control plane**

```bash
sudo -i
export KUBECONFIG=/etc/kubernetes/admin.conf
umask 077
kubectl -n kube-public get cm cluster-info -o yaml > /root/info-before.yaml
kubectl -n kube-public get cm cluster-info \
  -o jsonpath='{.data.kubeconfig}' > /root/published.conf
grep 'server:' /root/published.conf
kubectl config view --minify -o jsonpath='{.clusters[0].cluster.server}'
```{{copy}}

Compare both URLs with the intended stable endpoint. Check the expected CA using an independently trusted copy. Only process the extracted kubeconfig after inspecting its contents. The standard document contains public cluster data.

**02   Compare the advertised CA certificate**

```bash
grep 'certificate-authority-data:' /root/published.conf
openssl x509 -in /etc/kubernetes/pki/ca.crt -noout -fingerprint -sha256
```{{copy}}

For a single embedded CA, copy only its base64 value in place of VALUE and run the command below. A CA bundle needs each certificate checked separately.

```bash
echo 'VALUE' | base64 -d | openssl x509 -noout -fingerprint -sha256
```{{copy}}

**03   Correct the source before refreshing discovery**

If admin.conf is stale, repair it first. This exercise assumes a verified admin.conf and reviewed configuration. Check the A15 dry run and obtain authorization for the bootstrap RBAC and token changes.

```bash
kubeadm init phase bootstrap-token --config /root/recovery.yaml \
  --skip-token-print
kubectl -n kube-public get cm cluster-info -o yaml
```{{copy}}

Kubeadm v1.37 creates or updates this ConfigMap using the administrative cluster entry. Recheck the server, CA and jws-kubeconfig key for the live token ID. A certificate fingerprint and the join command’s public-key hash measure different bytes.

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

Terminal help: `startexam help A27`

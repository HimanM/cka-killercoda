## A22 · The API works but the node is missing

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

In a failed bootstrap, upload-config completed but mark-control-plane could not find controlplane. An administrator can now list Nodes. Kubelet logs Unauthorized. Decide when it is safe to resume.

**Question**

Node condition and kubelet service to check before marking the node

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/A22.answer`

Select **Check** after solving. For details run `verifyexam A22`. Read the prompt again with `cat ~/A22.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Marking a node can apply a NoSchedule taint. Compare it with the intended playground policy. Reaching this checkpoint does not establish that workers can discover the API.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Compare the advertised endpoint, bootstrap token lifetime and CA pin. An obsolete URL fails before authentication. Confirm discovery and kubelet registration separately before attempting another join.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **kubeadm join**. Choose [kubeadm join](https://kubernetes.io/docs/reference/setup-tools/kubeadm/kubeadm-join/), then use Ctrl+F for `discovery`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/A22.answer`

```plain
Ready kubelet
```{{copy}}

**01   Inspect the kubelet identity separately**

```bash
sudo -i
export KUBECONFIG=/etc/kubernetes/admin.conf
kubectl get nodes
journalctl -u kubelet -n 45 --no-pager
cd /var/lib/kubelet/pki
openssl x509 -in kubelet-client-current.pem -noout -subject -issuer -dates
openssl verify -CAfile /etc/kubernetes/pki/ca.crt kubelet-client-current.pem
kubectl get csr
```{{copy}}

Check the clock, intended CA, system:node:controlplane subject, system:nodes group and configured API. The observed 401 alone cannot prove a stale CA. If the identity is valid, inspect endpoint and the credential actually loaded before replacing anything.

**02   Only for a confirmed stale local client**

Use this on the lab control plane with its matching CA key and reviewed node name. First preserve the files. Move only existing client files. Keep serving certificates in place. Stop if the backup path already exists.

```bash
mkdir -m 700 /root/stale-client
systemctl stop kubelet
ls -l kubelet-client*.pem
mv kubelet-client*.pem /root/stale-client/
mv /etc/kubernetes/kubelet.conf /root/stale-client/
kubeadm init phase kubeconfig kubelet --config /root/recovery.yaml
systemctl start kubelet
kubectl get node controlplane
```{{copy}}

**03   Resume the failed phase after registration**

```bash
kubeadm init phase mark-control-plane --config /root/recovery.yaml
kubectl get node controlplane --show-labels
kubectl describe node controlplane
```{{copy}}

Marking a node can apply a NoSchedule taint. Compare it with the intended playground policy. Reaching this checkpoint does not establish that workers can discover the API.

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

Terminal help: `startexam help A22`

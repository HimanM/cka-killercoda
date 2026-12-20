## A6 · Bootstrap and join with kubeadm

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

Build a new lab control plane on 10.0.0.11. Use api.lab:6443 as the stable endpoint and the supplied CNI manifest configured for 10.244.0.0/16. Join one worker.

**Question**

Name the two long kubeadm init flags for the stable address and Pod network

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/A6.answer`

Select **Check** after solving. For details run `verifyexam A6`. Read the prompt again with `cat ~/A6.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Install one suitable Pod network. Installing two overlays to fix an empty /etc/cni/net.d can leave conflicting configurations. A working kubeadm init does not prove cross-node reachability.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Compare the advertised endpoint, bootstrap token lifetime and CA pin. An obsolete URL fails before authentication. Confirm discovery and kubelet registration separately before attempting another join.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **kubeadm join**. Choose [kubeadm join](https://kubernetes.io/docs/reference/setup-tools/kubeadm/kubeadm-join/), then use Ctrl+F for `discovery`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/A6.answer`

```plain
--control-plane-endpoint --pod-network-cidr
```{{copy}}

**Initialize the designated new host**

Assume compatible kubeadm, kubelet, kubectl and a working CRI. Verify the endpoint resolves and forwards to this API node. Run the following as root on cp1 only, never as a repair of an existing cluster.

```bash
kubeadm init --apiserver-advertise-address=10.0.0.11 \
  --control-plane-endpoint=api.lab:6443 \
  --pod-network-cidr=10.244.0.0/16 \
  --cri-socket=unix:///run/containerd/containerd.sock
export KUBECONFIG=/etc/kubernetes/admin.conf
kubectl get nodes
kubectl apply -f /opt/lab/cni.yaml
kubectl -n kube-system get pods -o wide
kubeadm token create --ttl 30m --print-join-command
```{{copy}}

**Join w2**

Run the generated join command as root on the worker. Preserve the token and discovery CA hash exactly. If multiple runtimes exist, append the intended --cri-socket. Keep the token out of shared logs. Return to the admin host for verification.

```bash
kubectl wait node/w2 --for=condition=Ready --timeout=180s
kubectl -n kube-system rollout status deployment/coredns
kubectl get nodes -o wide
kubectl get pods -A -o wide
```{{copy}}

If the join times out, test DNS and TCP 6443 from w2. A bad discovery hash points to incorrect trust material. A node that registers but stays NotReady needs kubelet and CNI diagnostics.

Install one suitable Pod network. Installing two overlays to fix an empty /etc/cni/net.d can leave conflicting configurations. A working kubeadm init does not prove cross-node reachability.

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

Terminal help: `startexam help A6`

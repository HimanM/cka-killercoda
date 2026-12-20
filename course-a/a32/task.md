## A32 · Regenerate and install admin access

In this disposable lab only, generate a fresh admin.conf in /root/issued using ~/cluster.yaml. Install it as learner’s default kubectl configuration. Keep the system admin.conf and the existing CA intact. Prove administrative access from learner’s login shell.

Select **Check** after solving. For details run `verifyexam A32`. Read the prompt again with `cat ~/A32.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Use the narrow kubeadm phase with a separate output directory. Existing valid files can be reused by kubeadm, so start with an empty directory.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Read the endpoint from the existing cluster configuration and use an empty output directory. A preexisting admin.conf can be reused without generating a new key. Test the staged file before changing a default.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **kubeadm init phase kubeconfig**. Choose [kubeadm init phase](https://kubernetes.io/docs/reference/setup-tools/kubeadm/kubeadm-init-phase/), then use Ctrl+F for `kubeconfig admin`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

**01   Establish a trusted baseline**

```bash
cd ~
kubectl config view --minify | grep server
grep -E 'controlPlaneEndpoint|certificatesDir|kubernetesVersion' cluster.yaml
ls /etc/kubernetes/pki/ca.*
mkdir -m 700 issued
```{{copy}}

The supplied ClusterConfiguration comes from this kubeadm cluster. The phase needs its signing key. If the control plane uses an external CA, stop and use that operator’s signing procedure.

**02   Generate only the administrator kubeconfig**

```bash
kubeadm init phase kubeconfig admin --config cluster.yaml \
  --kubeconfig-dir /root/issued
kubectl --kubeconfig=issued/admin.conf get nodes
kubectl --kubeconfig=issued/admin.conf auth whoami
```{{copy}}

Expect the same two nodes and kubernetes-admin. A wrong endpoint or trust error here must be resolved before distributing the file. Never copy ca.key or super-admin.conf to a user.

**03   Install and verify the default path**

```bash
install -d -m 700 -o learner -g learner /home/learner/.kube
install -m 600 -o learner -g learner issued/admin.conf /home/learner/.kube/config
su - learner
unset KUBECONFIG
kubectl get nodes
kubectl auth can-i create namespaces
exit
```{{copy}}

Expect yes. This credential is privileged. Use it only for the specifically authorized administrator in this disposable exercise. For ordinary users, issue restricted credentials as in A31.

**Check the active context and its user**

Illustrative excerpt only. Read these fields in your own output. Do not apply this example.

```yaml
current-context: practice
contexts:
  - name: practice
    context:
      cluster: lab
      user: learner
      namespace: shop
```

</details>

Terminal help: `startexam help A32`

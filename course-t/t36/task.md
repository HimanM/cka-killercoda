Commands using kubeconfig `~/admin-lab.conf` fail even though the cluster is healthy. Repair `~/admin-lab.conf` so `kubectl` queries succeed.

- Do not enable `insecure-skip-tls-verify`.
- Do not modify `/etc/kubernetes/admin.conf` or cluster PKI files.

Select **Check** when finished.

<details><summary>Tip</summary>

Compare the cluster server endpoint and embedded CA certificate in ~/admin-lab.conf against /etc/kubernetes/admin.conf and /etc/kubernetes/pki/ca.crt.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

When a single kubeconfig fails against a healthy API server, inspect both the server endpoint and the embedded certificate authority data before touching cluster PKI or disabling TLS verification.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **configure access multiple clusters**. Choose [Configure Access to Multiple Clusters](https://kubernetes.io/docs/tasks/access-application-cluster/configure-access-multiple-clusters/), then use Ctrl+F for `set-cluster`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

**01   Compare the client config with the trusted cluster config**

```bash
kubectl --kubeconfig ~/admin-lab.conf get nodes
kubectl --kubeconfig ~/admin-lab.conf config view --minify
kubectl --kubeconfig /etc/kubernetes/admin.conf config view --minify
```{{copy}}

The broken client targets port `6444` instead of `6443` and embeds `/etc/kubernetes/pki/front-proxy-ca.crt` instead of `/etc/kubernetes/pki/ca.crt`.

**Expected cluster section structure**

```yaml
clusters:
- name: kubernetes
  cluster:
    certificate-authority-data: <base64 of /etc/kubernetes/pki/ca.crt>
    server: https://<controlplane-ip>:6443
```{{copy}}

**02   Update ~/admin-lab.conf without touching system files**

```bash
SERVER=$(kubectl --kubeconfig /etc/kubernetes/admin.conf config view --minify -o jsonpath='{.clusters[0].cluster.server}')
CLUSTER=$(kubectl --kubeconfig ~/admin-lab.conf config view --minify -o jsonpath='{.clusters[0].name}')
kubectl --kubeconfig ~/admin-lab.conf config set-cluster "$CLUSTER" \
  --server="$SERVER" \
  --certificate-authority=/etc/kubernetes/pki/ca.crt \
  --embed-certs=true
kubectl --kubeconfig ~/admin-lab.conf get nodes
```{{copy}}

</details>

Terminal help: startexam help T36

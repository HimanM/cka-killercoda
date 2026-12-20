## A9 · Log in with the certificate you issued

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

Use mira.crt and mira.key from A3 with the RoleBinding in A4. Demonstrate actual authentication without impersonation. Leave the administrator’s default context unchanged.

**Question**

Two kubectl words that reveal the authenticated identity

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/A9.answer`

Select **Check** after solving. For details run `verifyexam A9`. Read the prompt again with `cat ~/A9.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

The embedded kubeconfig now contains private key material. Protect it like mira.key. If whoami shows admin, check which kubeconfig and user your command actually selected.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Follow the active context to its cluster and user. Embedded credentials remove dependencies on paths under another home directory. Test whoami and one permitted and denied operation as the destination user.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **configure access multiple clusters**. Choose [Configure Access to Multiple Clusters](https://kubernetes.io/docs/tasks/access-application-cluster/configure-access-multiple-clusters/), then use Ctrl+F for `set-credentials`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/A9.answer`

```plain
auth whoami
```{{copy}}

**Copy only the public cluster information**

Read the trusted server address and copy its public CA to a private directory with the issued files. Replace https://api.lab:6443 with the observed address. Use a new mira.config file for every command below.

```bash
umask 077
k config view --minify | grep 'server:'
k config view --minify --flatten --raw \
  -o jsonpath='{.clusters[0].cluster.certificate-authority-data}' |
  base64 -d > server.crt
openssl x509 -in server.crt -noout -subject
```{{copy}}

**Build a separate client**

```bash
alias k=kubectl
k --kubeconfig=mira.config config set-cluster practice \
  --server=https://api.lab:6443 --certificate-authority=server.crt \
  --embed-certs=true
k --kubeconfig=mira.config config set-credentials mira \
  --client-key=mira.key --client-certificate=mira.crt --embed-certs=true
k --kubeconfig=mira.config config set-context test \
  --cluster=practice --user=mira --namespace=shop
k --kubeconfig=mira.config config use-context test
k --kubeconfig=mira.config auth whoami
k --kubeconfig=mira.config get pods
k --kubeconfig=mira.config auth can-i get pods --subresource=log
k --kubeconfig=mira.config auth can-i delete pods
k --kubeconfig=mira.config auth can-i get secrets
k --kubeconfig=mira.config -n data get pods
```{{copy}}

**Observed answer**

The signed certificate authenticated as mira. The shop Pod list worked and the three authorization checks returned yes, no and no. Listing Pods in data returned Forbidden naming mira and data. The final failure is intentional.

The embedded kubeconfig now contains private key material. Protect it like mira.key. If whoami shows admin, check which kubeconfig and user your command actually selected.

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

Terminal help: `startexam help A9`

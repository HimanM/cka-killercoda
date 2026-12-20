## A31 · Install a restricted default kubeconfig

Use the signed reporter credential and endpoint under /root/access. Give the Linux user learner a self-contained default kubeconfig. Use context reports and namespace reports. Verify Pod list works and Secret list is denied. Leave root’s access intact.

Select **Check** after solving. For details run `verifyexam A31`. Read the prompt again with `cat ~/A31.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Build a new file with an explicit path, then test from a login shell. An inherited KUBECONFIG can hide a misplaced default file.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Follow the active context to its cluster and user. Embedded credentials remove dependencies on paths under another home directory. Test whoami and one permitted and denied operation as the destination user.

**Find it from kubernetes.io**

Open kubernetes.io and use **Search this site**. Enter **configure access multiple clusters**. Choose [Configure Access to Multiple Clusters](https://kubernetes.io/docs/tasks/access-application-cluster/configure-access-multiple-clusters/), then use Ctrl+F for `set-credentials`.

**Worked solution**

**01   Read the identity and the trusted endpoint**

```bash
cd /root/access
cat endpoint
openssl x509 -in client.crt -noout -subject -dates
openssl verify -CAfile /etc/kubernetes/pki/ca.crt client.crt
```{{copy}}

Expect CN=reporter. Replace API_URL below with the complete printed https URL including its port. The context is a local alias. Authentication comes from the certificate, and the existing RoleBinding grants access.

**02   Build the file without touching root’s current context**

```bash
umask 077
kubectl --kubeconfig=reports.conf config set-cluster lab --server=API_URL \
  --certificate-authority=/etc/kubernetes/pki/ca.crt --embed-certs=true
kubectl --kubeconfig=reports.conf config set-credentials reporter \
  --client-certificate=client.crt --client-key=client.key --embed-certs=true
kubectl --kubeconfig=reports.conf config set-context reports \
  --cluster=lab --user=reporter --namespace=reports
kubectl --kubeconfig=reports.conf config use-context reports
kubectl --kubeconfig=reports.conf config view --minify
```{{copy}}

Confirm the server, context, user and namespace. Embedded data lets learner use the file without access to /root. Avoid printing private key material.

**03   Install for the intended Linux user**

```bash
install -d -m 700 -o learner -g learner /home/learner/.kube
install -m 600 -o learner -g learner reports.conf /home/learner/.kube/config
su - learner
unset KUBECONFIG
kubectl config current-context
kubectl auth whoami
kubectl get pods
kubectl auth can-i list secrets
exit
```{{copy}}

Expect context reports and identity reporter. An empty list is a successful response in this namespace. The final answer must be no. Return to the root shell before grading.

**04   Interpret failures**

A file permission error happens before an API request. Check ownership of both the directory and the file. A trust error requires checking the endpoint and CA. A Forbidden response from reporter means the request reached authorization. Inspect the RoleBinding before changing credentials.

</details>

Terminal help: `startexam help A31`

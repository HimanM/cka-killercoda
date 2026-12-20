## A3 · Request a user certificate

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

Create a one-day client certificate request for mira. Submit it as mira-lab, inspect the actual request before authorized approval and save the issued certificate. Keep the private key local.

**Question**

Kubernetes signer for a normal API client, then requested lifetime in seconds

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/A3.answer`

Select **Check** after solving. For details run `verifyexam A3`. Read the prompt again with `cat ~/A3.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

The request object name is arbitrary. The common name supplies the username and organization fields become groups. Grant permissions separately. Never put a routine user in system:masters.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Read the CSR subject and usage before approving it. CN sets the username and organizations become groups. Match the signed leaf to the original public key, then check expiry and trust independently of RBAC.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **certificate signing requests**. Choose [Issue a Certificate for a Kubernetes API Client Using a CertificateSigningRequest](https://kubernetes.io/docs/tasks/tls/certificate-issue-client-csr/), then use Ctrl+F for `Create private key`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/A3.answer`

```plain
kubernetes.io/kube-apiserver-client 86400
```{{copy}}

**Generate and submit**

```bash
umask 077
openssl genrsa -out mira.key 2048
openssl req -new -key mira.key -out mira.csr -subj /CN=mira
base64 -w0 mira.csr
echo
vi mira.yaml
```{{copy}}

Replace BASE64 with the complete single line printed above.

**mira.yaml   /   replace BASE64**

```yaml
apiVersion: certificates.k8s.io/v1
kind: CertificateSigningRequest
metadata:
  name: mira-lab
spec:
  request: BASE64
  signerName: kubernetes.io/kube-apiserver-client
  expirationSeconds: 86400
  usages:
    - client auth
```{{copy}}

```bash
alias k=kubectl
k create -f mira.yaml
```{{copy}}

**Check the subject, signer and requested usages**

```bash
kubectl get csr mira-lab -o yaml
kubectl get csr mira-lab -o jsonpath='{.spec.request}' |
  base64 -d | openssl req -noout -subject -verify -text
kubectl certificate approve mira-lab
kubectl get csr mira-lab
```{{copy}}

A trusted approver must verify who requested access and whether the subject is authorized. The signer issues the certificate separately. Wait for Approved,Issued before extracting it.

```bash
kubectl get csr mira-lab -o jsonpath='{.status.certificate}' |
  base64 -d > mira.crt
openssl x509 -in mira.crt -noout -subject -issuer -dates
```{{copy}}

The request object name is arbitrary. The common name supplies the username and organization fields become groups. Grant permissions separately. Never put a routine user in system:masters.

</details>

Terminal help: `startexam help A3`

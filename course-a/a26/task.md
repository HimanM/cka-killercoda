## A26 · From CSR approval to a working client

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

A user’s request shows Approved but the exported file is empty. Repair the handoff without signing a new administrative identity or sharing the CA key. Use the intended CSR name from A3.

**Question**

Status field containing an issued CSR certificate, using dot notation

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/A26.answer`

Select **Check** after solving. For details run `verifyexam A26`. Read the prompt again with `cat ~/A26.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

A trusted client certificate can still receive Forbidden. Confirm the authenticated username before changing RBAC. Reissuing a broader credential obscures the original fault.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Approved is an authorization decision. Issued means a signer has populated status.certificate. Wait for both before decoding the result and check whoami with the new identity.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **certificate signing requests**. Choose [Issue a Certificate for a Kubernetes API Client Using a CertificateSigningRequest](https://kubernetes.io/docs/tasks/tls/certificate-issue-client-csr/), then use Ctrl+F for `Get the certificate`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/A26.answer`

```plain
status.certificate
```{{copy}}

**01   Separate approval from issuance**

```bash
alias k=kubectl
k get csr mira-lab -o wide
k describe csr mira-lab
k get csr mira-lab -o jsonpath='{.spec.request}' | base64 -d \
  | openssl req -noout -subject -verify
```{{copy}}

Read the requester, signerName, requested usages and decoded subject. Approval records authorization. A signer still needs an active signing controller and suitable key material. Check the signing controller if status.certificate stays empty. Avoid approving an unknown request.

**02   Capture the certificate while it is available**

```bash
umask 077
k get csr mira-lab -o jsonpath='{.status.certificate}' | base64 -d > mira.crt
ls -l mira.crt
openssl x509 -in mira.crt -noout -subject -issuer -dates
openssl x509 -in mira.crt -pubkey -noout | sha256sum
openssl pkey -in mira.key -pubout | sha256sum
```{{copy}}

Use a fresh output path. Both hashes are over the encoded public key and should agree. An approved CSR can be removed by Kubernetes garbage collection after roughly an hour. Keep the issued certificate and original private key in their intended protected location.

**03   Test identity and authorization independently**

```bash
alias k=kubectl
k --kubeconfig=mira.config auth whoami
k --kubeconfig=mira.config -n shop auth can-i get pods
k --kubeconfig=mira.config -n shop auth can-i delete secrets
```{{copy}}

Build the isolated kubeconfig as in A9 before the final checks. The common name identifies the user. Organization entries can become groups. Use a namespaced RoleBinding for ordinary access.

A trusted client certificate can still receive Forbidden. Confirm the authenticated username before changing RBAC. Reissuing a broader credential obscures the original fault.

**Read the client CSR signer and intended use**

Illustrative excerpt only. Read these fields in your own output. Do not apply this example.

```yaml
spec:
  signerName: kubernetes.io/kube-apiserver-client
  usages:
    - client auth
```

</details>

Terminal help: `startexam help A26`

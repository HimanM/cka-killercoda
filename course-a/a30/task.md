## A30 · Issue a Kubernetes client certificate

Issue a client credential for iris with no groups. Use a new RSA key ~/iris.key and a certificates.k8s.io/v1 request named iris. Request one hour and only client auth. Save the signed PEM as ~/iris.crt. Do not grant any roles.

Select **Check** after solving. For details run `verifyexam A30`. Read the prompt again with `cat ~/A30.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

A private key stays on the client. Only the public signing request goes to the API. Inspect the subject before approval.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Read the CSR subject and usage before approving it. CN sets the username and organizations become groups. Match the signed leaf to the original public key, then check expiry and trust independently of RBAC.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **certificate signing requests**. Choose [Issue a Certificate for a Kubernetes API Client Using a CertificateSigningRequest](https://kubernetes.io/docs/tasks/tls/certificate-issue-client-csr/), then use Ctrl+F for `Create private key`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

**01   Generate a private key and a request**

```bash
cd ~
umask 077
openssl genrsa -out iris.key 2048
openssl req -new -key iris.key -subj /CN=iris -out iris.csr
openssl req -in iris.csr -noout -subject -verify
base64 -w0 iris.csr
```{{copy}}

Copy the single encoded line into request below. CN becomes the Kubernetes username. An organization would add a group, so leave it out. The private key must never appear in the manifest.

**iris.yaml**

```yaml
apiVersion: certificates.k8s.io/v1
kind: CertificateSigningRequest
metadata:
  name: iris
spec:
  request: REPLACE_WITH_BASE64_CSR
  signerName: kubernetes.io/kube-apiserver-client
  expirationSeconds: 3600
  usages:
    - client auth
```{{copy}}

**02   Review the submitted request before approval**

```bash
kubectl create -f iris.yaml
kubectl get csr iris -o jsonpath='{.spec.request}' | base64 -d | \
  openssl req -noout -subject -verify
kubectl get csr iris -o yaml
```{{copy}}

Confirm CN=iris, the client signer and the usage before continuing. Only approve this lab request. The CSR object is cluster-scoped.

**03   Retrieve the signed credential**

```bash
kubectl certificate approve iris
kubectl get csr iris
kubectl get csr iris -o jsonpath='{.status.certificate}' | base64 -d > iris.crt
openssl x509 -in iris.crt -noout -subject -issuer -dates
openssl verify -CAfile /etc/kubernetes/pki/ca.crt iris.crt
```{{copy}}

Wait for Approved,Issued before extracting the certificate. Approval records consent. The signing controller must still publish the PEM. If extraction produced an empty file, repeat the get command once Issued appears.

**04   Prove that the credential belongs to this key**

```bash
openssl pkey -in iris.key -pubout > iris-public.pem
openssl x509 -in iris.crt -pubkey -noout > issued-public.pem
diff iris-public.pem issued-public.pem
ls -l iris.key
```{{copy}}

No differences means both public keys agree. Verify that iris.key is accessible only to the owner. The issuer and validity interval should match the intended cluster and the short lifetime. Issuance authenticates iris. A RoleBinding would be a separate authorization decision.

</details>

Terminal help: `startexam help A30`

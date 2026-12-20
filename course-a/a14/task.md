## A14 · Build a disposable CA and client

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

In an isolated directory, sign a one-day client certificate for jane in group developers. Verify both purpose and issuer. Do not use an existing cluster signing key or configure a real API to trust this exercise.

**Question**

OpenSSL verify purpose for client authentication and flag for the issuer file

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/A14.answer`

Select **Check** after solving. For details run `verifyexam A14`. Read the prompt again with `cat ~/A14.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

A certificate signed by this disposable CA should fail against your ordinary cluster. Keep private keys out of shared files.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Read the CSR subject and usage before approving it. CN sets the username and organizations become groups. Match the signed leaf to the original public key, then check expiry and trust independently of RBAC.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **certificate signing requests**. Choose [Issue a Certificate for a Kubernetes API Client Using a CertificateSigningRequest](https://kubernetes.io/docs/tasks/tls/certificate-issue-client-csr/), then use Ctrl+F for `Create private key`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/A14.answer`

```plain
sslclient -CAfile
```{{copy}}

**Issue the training root**

```bash
umask 077
mkdir -m 700 ca-practice
cd ca-practice
openssl genrsa -out lab-ca.key 2048
openssl req -x509 -new -key lab-ca.key -days 7 -sha256 \
  -subj '/CN=Training Root' -out lab-ca.crt \
  -addext 'basicConstraints=critical,CA:TRUE' \
  -addext 'keyUsage=critical,keyCertSign,cRLSign'
```{{copy}}

**Sign the leaf with a specific purpose**

```bash
openssl genrsa -out jane.key 2048
openssl req -new -key jane.key -out jane.csr \
  -subj '/CN=jane/O=developers'
openssl req -in jane.csr -noout -verify -subject
printf '%s\n' 'basicConstraints=critical,CA:FALSE' \
  'keyUsage=critical,digitalSignature' \
  'extendedKeyUsage=clientAuth' > client.ext
openssl x509 -req -in jane.csr -CA lab-ca.crt -CAkey lab-ca.key \
  -CAcreateserial -days 1 -sha256 -extfile client.ext -out jane.crt
openssl verify -purpose sslclient -CAfile lab-ca.crt jane.crt
openssl x509 -in jane.crt -noout -issuer -subject -dates
```{{copy}}

**What the result proves**

Expect jane.crt: OK, issuer Training Root and the requested subject. The common name maps to a Kubernetes user only when the API trusts the signer for clients. Organization values become groups. Authorization is a separate decision.

**Variant   Issue a real lab identity**

For a kubeadm practice cluster use A3 and A9. Submit the CSR, review the requested subject and usages before approval, retrieve the issued certificate and test the requested RBAC permissions.

A certificate signed by this disposable CA should fail against your ordinary cluster. Keep private keys out of shared files.

**Read the client CSR signer and intended use**

Illustrative excerpt only. Read these fields in your own output. Do not apply this example.

```yaml
spec:
  signerName: kubernetes.io/kube-apiserver-client
  usages:
    - client auth
```

</details>

Terminal help: `startexam help A14`

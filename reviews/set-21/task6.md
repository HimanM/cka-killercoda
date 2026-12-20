## L15b · Find the failing virtual host

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

Repair 31   /   The Gateway serves a valid certificate for one site. A second hostname reports a mismatch.

**Question**

Name the TLS handshake extension acronym selecting the host, then certificate name extension acronym

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/L15b.answer`

Select **Check** after solving. For details run `verifyexam L15b`. Read the prompt again with `cat ~/L15b.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Use the evidence in the question. Enter only the values in the requested order.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Compare the HTTPS listener hostname, certificate reference and certificate SAN. Test with the correct SNI name and a trusted CA. A successful TLS handshake alone cannot prove the intended route matched.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **gateway API**. Choose [Gateway API](https://kubernetes.io/docs/concepts/services-networking/gateway/), then use Ctrl+F for `Gateway`. Check the installed version with kubectl explain.

[TLS Configuration](https://gateway-api.sigs.k8s.io/guides/user-guides/tls/)

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/L15b.answer`

```plain
SNI SAN
```{{copy}}

```bash
alias k=kubectl
k -n edge get gateway edge -o yaml
openssl s_client -connect 192.0.2.10:443 -servername b.shop.test </dev/null \
  2>/dev/null | openssl x509 -noout -ext subjectAltName
```{{copy}}

Check listener hostname, certificateRefs and the served SAN. Point the intended HTTPS listener at the approved matching TLS Secret. Test with curl --resolve b.shop.test:443:192.0.2.10 https://b.shop.test/ using the trusted CA. Repeat for the first site.

A Host header arrives after TLS negotiation. Use the intended DNS name for both SNI and HTTP.

</details>

Terminal help: `startexam help L15b`

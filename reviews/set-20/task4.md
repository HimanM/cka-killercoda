## L11b · Access denied and kubelet identity

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

Repair 28   /   The worker reports Unauthorized after certificate rotation. Request access works for an administrator.

**Question**

Give the current kubelet client PEM symlink basename

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/L11b.answer`

Select **Check** after solving. For details run `verifyexam L11b`. Read the prompt again with `cat ~/L11b.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Use the evidence in the question. Enter only the values in the requested order.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Read the kubelet client certificate dates and identity before examining pending requests. Approve only a verified node identity and confirm a new heartbeat after the kubelet reconnects.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **kubelet certificate rotation**. Choose [Configure Certificate Rotation for the Kubelet](https://kubernetes.io/docs/tasks/tls/certificate-rotation/), then use Ctrl+F for `rotation`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/L11b.answer`

```plain
kubelet-client-current.pem
```{{copy}}

```bash
sudo readlink -f /var/lib/kubelet/pki/kubelet-client-current.pem
sudo openssl x509 -in /var/lib/kubelet/pki/kubelet-client-current.pem \
  -noout -subject -issuer -dates
```{{copy}}

Check the node name, system:nodes group, clock, client file and trust chain. A kubelet.conf containing embedded expired data can override rotated files. Use T15 for the controlled repair. Confirm a renewing lease and the correct node identity.

The client used for logs and the client used by a node are different identities. Grant only the necessary rights to each.

</details>

Terminal help: `startexam help L11b`

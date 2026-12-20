## L27b · Which Service field changed?

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

Network 07   /   The Service refers to named target http. The new Pods declare only the port name web on 8080.

**Question**

Give the Service field and corrected named target

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/L27b.answer`

Select **Check** after solving. For details run `verifyexam L27b`. Read the prompt again with `cat ~/L27b.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Use the evidence in the question. Enter only the values in the requested order.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Trace Service port to targetPort and then to the actual socket. A named target must match the container port name. Check the resolved port in the EndpointSlice before retrying from a client.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **virtual IPs service proxies**. Choose [Service](https://kubernetes.io/docs/concepts/services-networking/service/), then use Ctrl+F for `targetPort`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/L27b.answer`

```plain
targetPort web
```{{copy}}

```bash
alias k=kubectl
k -n shop get deploy web -o yaml
k -n shop edit svc front
k -n shop get endpointslice -l kubernetes.io/service-name=front -o yaml
```{{copy}}

Point targetPort at web when that name is common to all intended versions. Confirm the slice resolves the number 8080 and the client still connects on the old Service port. During a mixed rollout standardize a shared name on both templates first.

A named port is resolved per Pod. Read all matching slices when versions expose different numeric ports.

</details>

Terminal help: `startexam help L27b`

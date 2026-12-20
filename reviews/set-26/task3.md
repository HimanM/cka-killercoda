## L30a · Policy scope and leftover Flannel state

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

Network 11   /   An allow rule intended for role=front in team-a admits every Pod in team-a and matching Pods from elsewhere.

**Question**

How many peer list entries should contain both the namespace and Pod selectors?

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/L30a.answer`

Select **Check** after solving. For details run `verifyexam L30a`. Read the prompt again with `cat ~/L30a.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Use the evidence in the question. Enter only the values in the requested order.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Compare labels on the namespace and the source Pod. Conditions inside one peer are cumulative. Separate list entries allow alternatives. Test the correct Pod, a wrong label and the right label in the wrong namespace.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **network policies**. Choose [Network Policies](https://kubernetes.io/docs/concepts/services-networking/network-policies/), then use Ctrl+F for `namespaceSelector`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/L30a.answer`

```plain
1
```{{copy}}

```bash
alias k=kubectl
k -n shop get netpol allow-front -o yaml
k get ns team-a --show-labels
k -n shop edit netpol allow-front
```{{copy}}

Put namespaceSelector and podSelector under the same from item. Remove the second list dash before podSelector. Inspect other additive allows. Verify one allowed client, one wrong label in team-a and one matching label outside it.

</details>

Terminal help: `startexam help L30a`

**Written checkpoint.** No cluster resources are provisioned.

An allow rule intended for `role=front` in `team-a` admits every Pod in `team-a` and matching Pods from elsewhere.

### Question

How many peer list entries should contain both the namespace and Pod selectors?

Write only the requested values in order, separated by spaces with exact capitalization, and save them to `~/L30a.answer`.

Select **Check** when finished.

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

Terminal help: startexam help L30a

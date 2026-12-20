## K9 · Reset the right lab and retry

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

A second attempt starts with AlreadyExists errors. Another attempt shows an empty endpoint list and a third gives a perfect configuration score with failed requests. Recover the practice workflow safely.

**Question**

Safest way to obtain a pristine attempt, reuse or fresh?

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/K9.answer`

Select **Check** after solving. For details run `verifyexam K9`. Read the prompt again with `cat ~/K9.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

If your network policy test fails, repeat the same request before and after applying the rule. Use J13 to isolate the enforcement question.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Verify the context and starting objects before counting an attempt. Reusing an old session can leave successful objects behind or trigger AlreadyExists. Course controls are explained in K20. The kubectl reference covers the terminal checks.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **kubectl quick reference**. Choose [kubectl Quick Reference](https://kubernetes.io/docs/reference/kubectl/quick-reference/), then use Ctrl+F for `context`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/K9.answer`

```plain
fresh
```{{copy}}

**Diagnose before starting over**

Symptom · What to do  

Unexpected context · Stop. Reopen the disposable playground and verify the selected cluster and namespace.  

AlreadyExists · The setup ran earlier. Reuse the existing task only if its starting state is correct. A fresh session gives the cleanest retake.  

No cache assignment · Inspect kubectl -n place describe pod cache and check node readiness, taints and capacity.  

ImagePullBackOff · Inspect the exact registry error. Wait for a transient pull or use a permitted equivalent image consistently.  

Role forbidden · Check the current context and permissions. A restricted lab may prevent RBAC exercises.  

No endpoints · Compare the live selector, template labels, Ready status and port mapping.  

Both clients succeed · Verify the policy, other allow rules and the network plugin’s enforcement capability.  

**Generate a practice file**

In the playground terminal generate the first draft, open it in vi, edit the relevant fields, then use a server dry run. Here the ConfigMap must contain only the key env with value lab.

```bash
alias k=kubectl
k -n repair create cm scratch --from-literal=env=lab \
  --dry-run=client -o yaml > example.yaml
vi example.yaml
k apply --dry-run=server -f example.yaml
```{{copy}}

**Finish the session**

Save your notes and scores before the playground expires. End the session through its controls. The four setups create separate namespaces and leave node labels and static manifests alone.

If your network policy test fails, repeat the same request before and after applying the rule. Use J13 to isolate the enforcement question.

**Check the active context and its user**

Illustrative excerpt only. Read these fields in your own output. Do not apply this example.

```yaml
current-context: practice
contexts:
  - name: practice
    context:
      cluster: lab
      user: learner
      namespace: shop
```

</details>

Terminal help: `startexam help K9`

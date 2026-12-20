## F1 · The first minute on a host

From base, connect to the assigned host cp1. Save the names of Pods labelled tier=api in shop, sorted alphabetically, one per line without a header, in /tmp/api.names. Leave the cluster unchanged.

Stay on this control plane. It represents cp1. The sample Pods are ready to query.

Select **Check** after solving. For details run `verifyexam F1`. Read the prompt again with `cat ~/F1.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Return to base before each new SSH connection. Never reboot base. The exam browser permits Kubernetes documentation and blog, Helm docs, Gateway API docs for CKA and task-specific links. Recheck the current rules. Keep this book, Reddit and GitHub outside the exam.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Read the current context and server before editing. Compare the same operation using a known-good client. If only one client fails, repair its local selection or identity and repeat the request as that user.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **configure access multiple clusters**. Choose [Configure Access to Multiple Clusters](https://kubernetes.io/docs/tasks/access-application-cluster/configure-access-multiple-clusters/), then use Ctrl+F for `current-context`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

**Establish the boundary**

```bash
ssh cp1
hostname
whoami
alias k=kubectl
kubectl config current-context
kubectl config view --minify | grep -E 'server:|namespace:'
kubectl -n shop get pods -l tier=api --show-labels
```{{copy}}

Check type k first. On a practice terminal without the alias type kubectl or set alias k=kubectl. Replace all sample hosts, names, IDs and paths. Use a fresh backup location. Check the context again after sudo -i. Stop on an unexpected error.

**Write exactly the requested bytes**

```bash
kubectl -n shop get pods -l tier=api --sort-by=.metadata.name \
  -o custom-columns=NAME:.metadata.name --no-headers > /tmp/api.names
wc -l /tmp/api.names
cat -A /tmp/api.names
exit
```{{copy}}

Confirm the count matches the selected Pods. A dollar sign from cat -A marks a line ending. Avoid -o name when the answer needs bare names because it prefixes the resource type.

**Two hours under exam conditions**

The Linux Foundation lists 120 minutes and a 66% pass score. Try 75 minutes for a first pass, 35 for flagged problems and 10 for final checks. Record the host and exact unfinished step when you move on. These time splits are practice advice.

Return to base before each new SSH connection. Never reboot base. The exam browser permits Kubernetes documentation and blog, Helm docs, Gateway API docs for CKA and task-specific links. Recheck the current rules. Keep this book, Reddit and GitHub outside the exam.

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

Terminal help: `startexam help F1`

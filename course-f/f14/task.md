From Pod `events` in namespace `studio`, save the complete log to `~/all.log`, `INFO` and `ERROR` lines to `~/alerts.log`, and `ERROR` lines only to `~/errors.log`. Preserve original line order, duplicates, and spacing (the first word on each line is the severity).

Select **Check** when finished.

<details><summary>Tip</summary>

A search for ERROR anywhere also matches a debug message that mentions the word.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Capture once and filter the same stream twice. Anchoring a pattern at the beginning distinguishes a severity field from message content.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **kubectl logs**. Choose [kubectl logs](https://kubernetes.io/docs/reference/kubectl/generated/kubectl_logs/), then use Ctrl+F for `--previous`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

**01   Select the current instance**

```bash
kubectl -n studio get pod events
kubectl -n studio logs events > ~/all.log
cat ~/all.log
```{{copy}}

The name events refers to a Pod. The cluster event API would return a different data set. Avoid prefix and timestamp options because they change the first field.

**02   Derive both files without rewriting the records**

```bash
grep -E '^(INFO|ERROR) ' ~/all.log > ~/alerts.log
grep '^ERROR ' ~/all.log > ~/errors.log
wc -l ~/all.log ~/alerts.log ~/errors.log
cat ~/errors.log
```{{copy}}

The space after the severity prevents partial matches. Keep repeated failures because each is an observation. In this exercise you should see seven source lines, five selected alerts and two errors.

**The emitting container**

Illustrative excerpt only. Read these fields in your own output. Do not apply this example.

```yaml
spec:
  containers:
    - name: app
      image: busybox:1.36
```

</details>

Terminal help: startexam help F14

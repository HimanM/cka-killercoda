## X3a · Find the busiest workload accurately

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

A   Save the highest CPU-consuming Pod in shop as a single bare name in /tmp/hot. A second question asks which of its containers is responsible.

**Question**

Two kubectl top flags for sorting by CPU and omitting headers

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/X3a.answer`

Select **Check** after solving. For details run `verifyexam X3a`. Read the prompt again with `cat ~/X3a.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

With top pod -A the first field is the namespace and the second is the Pod. Save both only when requested.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Inspect per-container usage and make sure the requested scope and sort key match the question. A recent metrics sample describes consumption. It cannot substitute for requested CPU in a scheduling calculation.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **kubectl top**. Choose [kubectl top pod](https://kubernetes.io/docs/reference/kubectl/generated/kubectl_top/kubectl_top_pod/), then use Ctrl+F for `containers`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/X3a.answer`

```plain
--sort-by=cpu --no-headers
```{{copy}}

**Answer A   Rank and inspect the same sample**

```bash
alias k=kubectl
k -n shop top pod --sort-by=cpu --no-headers > /tmp/sample
head -3 /tmp/sample
head -1 /tmp/sample | awk '{print $1}' > /tmp/hot
cat /tmp/hot
k -n shop top pod web-abcde --containers
```{{copy}}

Use the Pod name in /tmp/hot instead of web-abcde. Check that the sample contains real metrics. A later request can show a different ranking.

**Compare requests and limits in the same container**

Illustrative excerpt only. Read these fields in your own output. Do not apply this example.

```yaml
resources:
  requests:
    cpu: 200m
    memory: 64Mi
  limits:
    memory: 256Mi
```

</details>

Terminal help: `startexam help X3a`

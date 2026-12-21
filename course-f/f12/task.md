#### Use the saved, headerless kubectl top samples ~/nodes.top and ~/pods.top. Save the highest memory user as context,node in ~/memory.txt and the highest CPU Pod across all namespaces as pod,namespace in ~/cpu.txt. Break ties alphabetically by node or by namespace then Pod.

Select **Check** or run `verifyexam F12`.

<details><summary>Tip</summary>

Compare absolute usage. A smaller machine can have a higher percentage while consuming fewer bytes.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Metrics are samples. Rank the same observation used by the question and identify units before sorting. A CPU request is a scheduling input.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **resource metrics pipeline**. Choose [Resource metrics pipeline](https://kubernetes.io/docs/tasks/debug/debug-cluster/resource-metrics-pipeline/), then use Ctrl+F for `kubectl top`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

**01   Read a live table and compare the saved columns**

```bash
kubectl top nodes --sort-by=memory
kubectl top pods -A --sort-by=cpu
head ~/nodes.top
head ~/pods.top
```{{copy}}

Setup captured real metrics after the load Pod started. New readings can differ. In the node sample, memory in Mi is column four. In the Pod sample, namespace and name precede CPU in millicores.

**02   Rank the frozen sample and export one record**

```bash
sort -k4,4nr -k1,1 ~/nodes.top | head -1
sort -k3,3nr -k1,1 -k2,2 ~/pods.top | head -1
kubectl config current-context
kubectl config current-context | tr -d '\n' > ~/memory.txt
sort -k4,4nr -k1,1 ~/nodes.top | head -1 \
  | awk '{print "," $1}' >> ~/memory.txt
sort -k3,3nr -k1,1 -k2,2 ~/pods.top | head -1 \
  | awk '{print $2 "," $1}' > ~/cpu.txt
cat ~/memory.txt ~/cpu.txt
```{{copy}}

Numeric reverse sort applies only to the measured column. The remaining keys sort ascending. Removing the context newline keeps the comma on the same line. Include system namespaces.

**Metrics API units**

Illustrative excerpt only. Read these fields in your own output. Do not apply this example.

```yaml
usage:
  cpu: 200000000n
  memory: 102400Ki
```

</details>

Terminal help: `startexam help F12`

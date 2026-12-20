## P3 · Repair a failed Helm revision

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

An upgrade of scout in tools selected a nonexistent image tag. Restore the known good revision 3 and preserve the release. A similarly named release exists in dev.

**Question**

Give the shortest Helm rollback command with release, revision and namespace flag in that order

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/P3.answer`

Select **Check** after solving. For details run `verifyexam P3`. Read the prompt again with `cat ~/P3.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

A manual kubectl image change can be overwritten by the next Helm upgrade. When the task specifies Helm, verify both the release history and the running workload.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Compare Helm history, the manifest of the attempted revision and the live Deployment. A rejected update can appear in history while the previous workload keeps running. Verify the intended release status and live image separately.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **deployments**. Choose [Deployments](https://kubernetes.io/docs/concepts/workloads/controllers/deployment/), then use Ctrl+F for `revision`. Confirm the Helm version and inspect the supplied chart values.

[helm rollback](https://helm.sh/docs/helm/helm_rollback/)

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/P3.answer`

```plain
helm rollback scout 3 -n tools
```{{copy}}

**Read the release and its workload**

```bash
helm version --short
helm list -A --filter '^scout$'
helm history scout -n tools
helm status scout -n tools
helm get values scout -n tools --revision 3
helm get manifest scout -n tools --revision 3 | grep 'image:'
kubectl -n tools get deploy,pods
kubectl -n tools describe pod scout-bad
```{{copy}}

Replace scout-bad with the actual failing Pod. Suppose the event says manifest unknown. Compare the rendered image in revision 3 with the failing workload. A registry authentication failure would instead call for checking pull credentials and ServiceAccount settings.

**Return to the specified revision**

```bash
helm rollback scout 3 -n tools --wait --timeout 3m
helm history scout -n tools
helm status scout -n tools
kubectl -n tools rollout status deploy/scout
kubectl -n tools get pods -o wide
```{{copy}}

Expect a new revision with the earlier workload settings. If the task requests a corrected upgrade instead, inspect defaults, preserve the intended values file and supply the exact image key for this chart.

```bash
helm upgrade scout ./agent -n tools -f lab.yaml \
  --set-string image.tag=1.28 --dry-run=client
```{{copy}}

**Decide what the operation can recover**

A Helm rollback does not reverse database migrations, restore deleted storage or undo every hook. For a controller upgrade, check whether old code can still read currently stored custom resources.

A manual kubectl image change can be overwritten by the next Helm upgrade. When the task specifies Helm, verify both the release history and the running workload.

</details>

Terminal help: `startexam help P3`

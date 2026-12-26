**Written checkpoint.** No cluster resources are provisioned.

Helm release `pilot` in namespace `flight` has revision `1` (`~/cka-mock/release/agent`, `nginx:1.28`, `2` replicas, selector `app=pilot`) and a failed revision `2` from `~/cka-mock/release/bad`.
- Roll back `pilot` to revision `1`, then upgrade to `nginx:1.29` using `~/cka-mock/release/agent` without uninstalling the release.
- Preserve `2` replicas and the original selector, and determine the revision numbers assigned to the rollback and the subsequent upgrade.

### Question

After revisions 1 and 2, which numbers are assigned to the successful rollback and subsequent successful upgrade?

Write only the requested values in order, separated by spaces with exact capitalization, and save them to `~/P21.answer`.

Select **Check** when finished.

<details><summary>Tip</summary>

Use helm rollback for Helm release history. A kubectl rollout undo modifies a workload and leaves Helm’s revision record untouched.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Compare Helm history, the manifest of the attempted revision and the live Deployment. A rejected update can appear in history while the previous workload keeps running. Verify the intended release status and live image separately.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **deployments**. Choose [Deployments](https://kubernetes.io/docs/concepts/workloads/controllers/deployment/), then use Ctrl+F for `revision`. Confirm the Helm version and inspect the supplied chart values.

[helm rollback](https://helm.sh/docs/helm/helm_rollback/)

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/P21.answer`

```plain
3 4
```{{copy}}

**01   Read the rollback target before using it**

```bash
helm get manifest pilot -n flight --revision 1 | grep -E 'app:|image:'
helm get values pilot -n flight --revision 1
helm rollback pilot 1 -n flight
helm history pilot -n flight
k -n flight get deploy pilot -o wide
```{{copy}}

Expect revision three to be deployed with nginx:1.28. Revision two remains in history as failed. The number 1 identifies the source of the rollback. Use the actual history numbers if this is a different cluster.

**02   Use the chart that preserves the selector**

```bash
diff -u agent/templates/deploy.yaml bad/templates/deploy.yaml
helm upgrade pilot ./agent -n flight --reuse-values \
  --set-string image.tag=1.29 --dry-run=client
```{{copy}}

Read selector and template labels together. Both should again use app=pilot. Verify two replicas. A change in the image string is allowed and triggers the Deployment rollout.

**03   Verify the new release and the workload separately**

```bash
helm upgrade pilot ./agent -n flight --reuse-values \
  --set-string image.tag=1.29
helm history pilot -n flight
helm get manifest pilot -n flight --revision 4 | grep 'image:'
k -n flight get deploy pilot -o wide
k -n flight rollout status deploy/pilot --timeout=90s
k -n flight get pods -l app=pilot -o wide
```{{copy}}

Helm 3.19 and 4.0.5 both recorded revision four with two desired replicas and nginx:1.29 in the test API. On a cluster with workers, expect 2/2 Ready. If the rollout stalls, read events and the new ReplicaSet before making another change.

Use helm rollback for Helm release history. A kubectl rollout undo modifies a workload and leaves Helm’s revision record untouched.

</details>

Terminal help: startexam help P21

## P3 · Repair a failed Helm revision

An upgrade of scout in tools selected a nonexistent image tag. Restore the known good revision 3 and preserve the release. A similarly named release exists in dev.

In tools, restore scout revision 3 via Helm rollback. Preserve both Deployment UIDs and the untouched dev release. Check grades Helm history and the live template. Inspect Pod readiness separately.

Select **Check** after solving. For details run `verifyexam P3`. Read the prompt again with `cat ~/P3.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Check the namespace and revision before rollback.

</details>

<details><summary>Solution and commands</summary>

```bash
helm list -A --filter '^scout$'
helm history scout -n tools
helm get manifest scout -n tools --revision 3 | grep image
helm rollback scout 3 -n tools
helm history scout -n tools
kubectl -n tools rollout status deploy/scout
```{{copy}}

Revision 3 requests nginx:1.28. Rollback creates a new revision. Leave dev unchanged.

</details>

Terminal help: `startexam help P3`

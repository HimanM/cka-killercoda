## L18b · Argo CD packaging decisions

Repair 29   /   Render the chart with existing CRDs managed separately. A previous render still contains a CustomResourceDefinition.

Adapted lab. Render ~/chart as cd in shop to ~/render.yaml. Omit the CRD but retain the Deployment. Inspect both the crds directory and the chart values.

Select **Check** after solving. For details run `verifyexam L18b`. Read the prompt again with `cat ~/L18b.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

A chart can render CRDs from templates as well.

</details>

<details><summary>Solution and commands</summary>

```bash
helm template cd ~/chart -n shop --skip-crds --set installCRDs=false > ~/render.yaml
```{{copy}}

</details>

Terminal help: `startexam help L18b`

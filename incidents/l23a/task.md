## L23a · The base image survives an overlay

Repair 43   /   A dev overlay should emit west-web in dev using nginx:1.29. It still emits shop and nginx:1.27.

Adapted lab. Fix ~/west so kubectl kustomize ~/west emits dev/west-web using nginx:1.29. Preserve ~/base.

Select **Check** after solving. For details run `verifyexam L23a`. Read the prompt again with `cat ~/L23a.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Inspect the rendered names, namespace and images.

</details>

<details><summary>Solution and commands</summary>

```bash
vi ~/west/kustomization.yaml
kubectl kustomize ~/west
```{{copy}}

Set namespace to dev and newTag to "1.29". Keep the base unchanged.

</details>

Terminal help: `startexam help L23a`

## X21a · Update a key without exposing a Secret

A   The shop/checkout Deployment consumes several settings. Add only MODE from ConfigMap settings to container app. Do not import other keys.

ConfigMap settings and Deployment checkout exist. Edit container app.

Select **Check** after solving. For details run `verifyexam X21a`. Read the prompt again with `cat ~/X21a.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Projected files update asynchronously. A subPath mount does not receive the usual projected volume updates. Recheck how the application reloads its configuration before declaring success.

</details>

<details><summary>Solution and commands</summary>

**Answer A   Select one key**

```bash
alias k=kubectl
k -n shop get cm settings -o yaml
k -n shop set env deploy/checkout -c app --from=configmap/settings \
  --keys=MODE --dry-run=server -o yaml
k -n shop set env deploy/checkout -c app --from=configmap/settings \
  --keys=MODE
k -n shop rollout status deploy/checkout
k -n shop exec deploy/checkout -c app -- printenv MODE
```{{copy}}

Check the configMapKeyRef in the live template. Environment variables are read when a container starts. If only the ConfigMap content changes later, restart the authorized Deployment and verify new Pods.

</details>

Terminal help: `startexam help X21a`

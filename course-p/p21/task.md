## P21 · Rollback creates another revision

Continue P20. The task explicitly asks for a rollback to the first release, followed by a corrected upgrade to nginx:1.29. Preserve the release, two replicas and original selector. Do not uninstall it.

Start with the failed upgrade already recorded. Use ~/cka-mock/release. Roll back pilot to 1 in flight, upgrade with agent and retain the Deployment UID, selector and two replicas.

Select **Check** after solving. For details run `verifyexam P21`. Read the prompt again with `cat ~/P21.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Recover the last good release first. Then use the chart with its original selector.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Compare Helm history, the manifest of the attempted revision and the live Deployment. A rejected update can appear in history while the previous workload keeps running. Verify the intended release status and live image separately.

**Find it from kubernetes.io**

Open kubernetes.io and use **Search this site**. Enter **deployments**. Choose [Deployments](https://kubernetes.io/docs/concepts/workloads/controllers/deployment/), then use Ctrl+F for `revision`. The Kubernetes page covers the objects. Use helm help and the chart values for Helm syntax.

**Worked solution**

```bash
cd ~/cka-mock/release
helm history pilot -n flight
helm rollback pilot 1 -n flight
helm upgrade pilot ./agent -n flight --reuse-values --set-string image.tag=1.29
helm history pilot -n flight
kubectl -n flight rollout status deploy/pilot
```{{copy}}

Check that the original Deployment still has two replicas. A replacement Deployment fails the identity check.

</details>

Terminal help: `startexam help P21`

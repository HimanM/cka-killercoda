## X20b · Stop a bad rollout and pause a good one

B   Update the nginx image to 1.28 and add MODE=blue. Trigger a single rollout after reviewing both changes. Assume the Deployment is initially healthy and unpaused.

Edit Deployment web and resume the rollout.

Select **Check** after solving. For details run `verifyexam X20b`. Read the prompt again with `cat ~/X20b.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

A paused rollout must be resumed before undo. If the task starts with a deliberately paused workload, confirm the intended final state before resuming it.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Compare current capacity with maximum surge and allowed unavailability. A quota can block an extra Pod. Confirm the rollout reaches the updated count while respecting the minimum available replicas.

**Find it from kubernetes.io**

Open kubernetes.io and use **Search this site**. Enter **deployments**. Choose [Deployments](https://kubernetes.io/docs/concepts/workloads/controllers/deployment/), then use Ctrl+F for `maxSurge`.

**Worked solution**

**Answer B   Group two template edits**

```bash
alias k=kubectl
k -n shop rollout pause deploy/web
k -n shop set image deploy/web nginx=nginx:1.28
k -n shop set env deploy/web -c nginx MODE=blue
k -n shop get deploy web -o yaml
k -n shop rollout resume deploy/web
k -n shop rollout status deploy/web
k -n shop rollout history deploy/web
```{{copy}}

Compare the resulting revision with the initial history. The change is complete when the latest ReplicaSet owns the desired ready replicas and the expected image and environment are present.

A paused rollout must be resumed before undo. If the task starts with a deliberately paused workload, confirm the intended final state before resuming it.

</details>

Terminal help: `startexam help X20b`

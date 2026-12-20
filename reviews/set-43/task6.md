## W5 · Choose the right health probe

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

A service needs up to 90 seconds to start. Stop routing to it when its dependency is down. Restart the process only when its own health endpoint fails repeatedly.

**Question**

Give the three probe keys in order for slow boot, traffic eligibility and restarting a stuck process

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/W5.answer`

Select **Check** after solving. For details run `verifyexam W5`. Read the prompt again with `cat ~/W5.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

If liveness checks the database, a database outage can restart every healthy web process. Keep it focused on whether restarting this container could help.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Read the probe result in Events before changing a timer. A 404 proves a server answered on that port. Readiness controls endpoint eligibility, so success means both Ready and a published backend.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **Configure probes**. Choose [Configure Liveness, Readiness and Startup Probes](https://kubernetes.io/docs/tasks/configure-pod-container/configure-liveness-readiness-startup-probes/), then use Ctrl+F for `periodSeconds`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/W5.answer`

```plain
startupProbe readinessProbe livenessProbe
```{{copy}}

**Put these fields on the application container**

**probe fragment**

```yaml
startupProbe:
  httpGet:
    path: /started
    port: 8080
  periodSeconds: 5
  failureThreshold: 24
readinessProbe:
  httpGet:
    path: /ready
    port: 8080
  periodSeconds: 5
  failureThreshold: 2
livenessProbe:
  httpGet:
    path: /live
    port: 8080
  periodSeconds: 10
  failureThreshold: 3
```{{copy}}

**Predict the outcome**

Event · Expected behavior  

Slow startup · The startup probe allows roughly 120 seconds. Until it succeeds, the other two probes wait.  

Dependency fails · A failing readiness probe removes the Pod from normal ready backends. The process keeps running.  

Process deadlocks · Repeated liveness failures trigger a container restart according to the restart policy.  

**Verify against the workload**

Edit the owning template, wait for rollout and inspect kubectl describe pod for failed probe events. Check EndpointSlice readiness alongside the restart count. A Deployment also replaces a deleted Pod through its ReplicaSet.

If liveness checks the database, a database outage can restart every healthy web process. Keep it focused on whether restarting this container could help.

</details>

Terminal help: `startexam help W5`

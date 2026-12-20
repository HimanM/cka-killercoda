## D20 · Deploy an additional scheduler

In placement, install a second scheduler from ~/deployment.yaml and ~/scheduler.yaml. Use profile audit-scheduler, ConfigMap audit-scheduler with key config.yaml and Lease audit-lock in placement. Bind the original invoice Pod through that scheduler. Do not change the default scheduler. ServiceAccount and RBAC are prepared.

Select **Check** after solving. For details run `verifyexam D20`. Read the prompt again with `cat ~/D20.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

The Pod selects a scheduler profile. Replicas of that scheduler coordinate through a common lock. Neither value is inferred from the Deployment name.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Trace the Pod’s schedulerName to a profile and compare the ConfigMap key with the mounted filename. Check the scheduler’s Lease and the Pod assignment separately. A running process alone proves neither.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **multiple schedulers**. Choose [Configure Multiple Schedulers](https://kubernetes.io/docs/tasks/extend-kubernetes/configure-multiple-schedulers/), then use Ctrl+F for `schedulerName`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

**01   Find what is waiting and inspect the scaffold**

```bash
cd ~
kubectl -n placement get pod invoice -o yaml
kubectl -n placement get pods -o wide
kubectl -n kube-system get lease kube-scheduler
cat scheduler.yaml
cat deployment.yaml
```{{copy}}

invoice is waiting for spec.schedulerName audit-scheduler. An ordinary default scheduler skips it. Read the volume name, mount path and --config argument. They tell you the exact ConfigMap name and file key needed inside each replica.

**02   Supply a profile and a separate election lock**

```bash
vi scheduler.yaml
```{{copy}}

**scheduler.yaml**

```yaml
apiVersion: kubescheduler.config.k8s.io/v1
kind: KubeSchedulerConfiguration
leaderElection:
  leaderElect: true
  resourceNamespace: placement
  resourceName: audit-lock
profiles:
  - schedulerName: audit-scheduler
```{{copy}}

This file is input to the scheduler binary. It belongs in the mounted ConfigMap. Sending it directly to kubectl apply would ask the API server to store a component configuration as a cluster resource.

**03   Start both replicas**

```bash
kubectl -n placement create configmap audit-scheduler \
  --from-file=config.yaml=scheduler.yaml
kubectl -n placement apply -f deployment.yaml
kubectl -n placement rollout status deploy/audit-scheduler --timeout=120s
kubectl -n placement get pods -o wide
```{{copy}}

Look for two Running scheduler Pods and a node for invoice. One replica actively schedules. The second waits to take over. A Deployment can show available replicas before the first scheduling decision is made.

**04   Distinguish a working process from a working scheduler**

```bash
kubectl -n placement get lease audit-lock -o yaml
kubectl -n placement describe pod invoice
kubectl -n placement logs -l app=audit-scheduler --tail=20
kubectl -n kube-system get lease kube-scheduler
```{{copy}}

Read holderIdentity and compare renewTime on two reads. The invoice event should show the custom scheduler and a node. The default Lease should still advance independently. A missing ConfigMap produces mount errors. A forbidden Lease update points to RBAC. An idle scheduler with an advancing Lease warrants comparing the Pod’s schedulerName to the profile.

</details>

Terminal help: `startexam help D20`

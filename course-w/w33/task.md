In namespace `studio`, repair `CronJob` `pulse` and Service `beacon` endpoint connectivity:
- Update `CronJob` `pulse` schedule to `* * * * *` and change only the target URL in its wget command to `http://beacon` while keeping the shell and wget flags.
- Ensure Pod `beacon` matches the Service `beacon` selector while preserving the Pod's `team` label and the Service's selector.
- Create a manual `Job` named `confirm` from `CronJob` `pulse` and verify it completes with output.

Select **Check** when finished.

<details><summary>Tip</summary>

An existing Job keeps the template it received at creation. Create a fresh test Job after repairing the CronJob.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Inspect the Service endpoints separately from the schedule. A valid cron expression can still be the wrong schedule for the task.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **cronjob**. Choose [CronJob](https://kubernetes.io/docs/concepts/workloads/controllers/cron-jobs/), then use Ctrl+F for `schedule`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

**01   Trace the existing failure**

```bash
kubectl -n studio logs job/broken
kubectl -n studio get cronjob pulse -o yaml
kubectl -n studio get svc beacon -o yaml
kubectl -n studio get pod beacon --show-labels
kubectl -n studio get endpointslice
```{{copy}}

The target hostname is obsolete. The Service selects app=beacon, but its Pod only has team=ops. The original schedule runs once per day.

**02   Repair and test without waiting for the next minute**

```bash
kubectl -n studio label pod beacon app=beacon
kubectl -n studio edit cronjob pulse
```{{copy}}

Set spec.schedule to "* * * * *". Edit the existing container command in spec.jobTemplate.spec.template.spec.containers.

**Container command**

```yaml
command: [sh, -c, "wget -T 3 -qO- http://beacon"]
```{{copy}}

```bash
kubectl -n studio get endpointslice
kubectl -n studio create job confirm --from=cronjob/pulse
kubectl -n studio wait job/confirm --for=condition=Complete --timeout=90s
kubectl -n studio logs job/confirm
```{{copy}}

Wait for the endpoint to appear before the test. The output must be the session token returned by the real backend. The original failed Job is useful evidence and may remain.

</details>

Terminal help: startexam help W33

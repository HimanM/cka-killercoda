## W10 · Run a scheduled job once on demand

Create a CronJob named report in shop. Run at minute 15 of every hour in UTC, prevent overlapping scheduled runs, and launch a one-off test without editing the schedule.

Use Etc/UTC. Name your test Job test-report.

Select **Check** after solving. For details run `verifyexam W10`. Read the prompt again with `cat ~/W10.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Forbid applies to scheduled Jobs from this same CronJob. A manually created Job can still overlap one. Suspending a schedule does not cancel an already running Job.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Read the schedule and jobTemplate separately. A one-off Job should use the template without changing the recurring schedule. Check its owner, completion and logs.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **cronjob**. Choose [CronJob](https://kubernetes.io/docs/reference/kubernetes-api/batch/cron-job-v1/), then use Ctrl+F for `schedule`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

**report.yaml**

```yaml
apiVersion: batch/v1
kind: CronJob
metadata:
  name: report
  namespace: shop
spec:
  schedule: "15 * * * *"
  timeZone: Etc/UTC
  concurrencyPolicy: Forbid
  successfulJobsHistoryLimit: 2
  jobTemplate:
    spec:
      backoffLimit: 2
      template:
        spec:
          restartPolicy: Never
          containers:
            - name: report
              image: busybox:1.36
              command: ["sh", "-c", "date -u && echo complete"]
```{{copy}}

**Test the template now**

```bash
kubectl apply -f report.yaml
kubectl -n shop create job test-report --from=cronjob/report
kubectl -n shop wait job/test-report --for=condition=Complete --timeout=90s
kubectl -n shop logs job/test-report
kubectl -n shop get jobs,cronjobs
```{{copy}}

The CronJob creates Jobs. Each Job manages Pods to completion. If the test fails, inspect the Job events and all Pods with the label batch.kubernetes.io/job-name=test-report. Never reuse a successful Job’s name for a new test while it still exists.

Forbid applies to scheduled Jobs from this same CronJob. A manually created Job can still overlap one. Suspending a schedule does not cancel an already running Job.

</details>

Terminal help: `startexam help W10`

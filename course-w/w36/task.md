Create CronJob `nightly-audit` in namespace `batch-ops` with the following configuration:

- Schedule `*/15 * * * *`
- Container `audit` using image `busybox:1.36` that prints `audit-complete`
- `concurrencyPolicy` set to `Forbid`
- `successfulJobsHistoryLimit` set to `3` and `failedJobsHistoryLimit` set to `1`
- `startingDeadlineSeconds` set to `60`
- `activeDeadlineSeconds` set to `30` on the Job template
- `restartPolicy` set to `OnFailure` or `Never`

Trigger a manual Job named `nightly-audit-test` from CronJob `nightly-audit` and verify that it completes with `audit-complete` in its logs.

Select **Check** when finished.

<details><summary>Tip</summary>

Note that startingDeadlineSeconds and concurrencyPolicy belong on spec, whereas activeDeadlineSeconds belongs on jobTemplate.spec.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Separate CronJob controller settings such as concurrencyPolicy and startingDeadlineSeconds from per-Job settings like activeDeadlineSeconds inside jobTemplate, then validate the template with a manual Job.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **cronjob**. Choose [CronJob](https://kubernetes.io/docs/concepts/workloads/controllers/cron-jobs/), then use Ctrl+F for `concurrencyPolicy`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

**01   Create CronJob nightly-audit**

**nightly-audit.yaml**

```yaml
apiVersion: batch/v1
kind: CronJob
metadata:
  name: nightly-audit
  namespace: batch-ops
spec:
  schedule: "*/15 * * * *"
  concurrencyPolicy: Forbid
  successfulJobsHistoryLimit: 3
  failedJobsHistoryLimit: 1
  startingDeadlineSeconds: 60
  jobTemplate:
    spec:
      activeDeadlineSeconds: 30
      template:
        spec:
          restartPolicy: OnFailure
          containers:
            - name: audit
              image: busybox:1.36
              command: [sh, -c, echo audit-complete]
```{{copy}}

```bash
kubectl apply -f nightly-audit.yaml
```{{copy}}

**02   Trigger a manual Job and verify completion**

```bash
kubectl -n batch-ops create job nightly-audit-test --from=cronjob/nightly-audit
kubectl -n batch-ops wait job/nightly-audit-test --for=condition=Complete --timeout=90s
kubectl -n batch-ops logs job/nightly-audit-test
```{{copy}}

</details>

Terminal help: startexam help W36

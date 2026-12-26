Create CronJob `nightly-audit` in namespace `batch-ops` with the following configuration:

- Schedule `*/15 * * * *`
- Container `audit` using image `busybox:1.36` that prints `audit-complete`
- `concurrencyPolicy` set to `Forbid`
- `successfulJobsHistoryLimit` set to `3` and `failedJobsHistoryLimit` set to `1`
- `startingDeadlineSeconds` set to `60`
- `activeDeadlineSeconds` set to `30` on the Job template
- `restartPolicy` set to `OnFailure` or `Never`

Trigger a manual Job named `nightly-audit-test` from CronJob `nightly-audit` and verify that it completes with `audit-complete` in its logs.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

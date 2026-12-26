Create a `CronJob` named `report` in namespace `shop`:
- Schedule it to run at minute `15` of every hour (`15 * * * *`) in time zone `Etc/UTC`.
- Set `concurrencyPolicy` to `Forbid` so scheduled runs do not overlap.
- Trigger a one-off `Job` named `test-report` from `CronJob` `report` without modifying the schedule.

Verify that `Job` `test-report` in namespace `shop` is created from `CronJob` `report`.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

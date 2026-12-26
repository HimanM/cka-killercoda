In namespace `studio`, repair `CronJob` `pulse` and Service `beacon` endpoint connectivity:
- Update `CronJob` `pulse` schedule to `* * * * *` and change only the target URL in its wget command to `http://beacon` while keeping the shell and wget flags.
- Ensure Pod `beacon` matches the Service `beacon` selector while preserving the Pod's `team` label and the Service's selector.
- Create a manual `Job` named `confirm` from `CronJob` `pulse` and verify it completes with output.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

Ignore the built-in `system-*` `PriorityClass` objects and inspect the existing user-defined `PriorityClass` values.

- Create a new `PriorityClass` named `high-priority` with `globalDefault` set to `false` and a value exactly `1` lower than the highest existing user-defined `PriorityClass`.
- Update Deployment `report-generator` in namespace `priority-lab` to use `high-priority`.
- Verify that the updated Deployment rolls out with a `Ready` Pod running at the assigned priority.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

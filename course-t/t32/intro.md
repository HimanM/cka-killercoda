In namespace `dispatch`, Pod `relay` was deleted and recreated under the same name, and the prior incident archive is stored in `~/relay-before.uid` and `~/relay-before.log`:
- Save the old and current Pod UIDs in that order, one per line, in `~/relay.ids`.
- Save the original `ERROR` log line from `~/relay-before.log` in `~/relay.error`.

Leave the replacement Pod `relay` running.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

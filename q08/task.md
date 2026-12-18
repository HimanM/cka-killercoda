Work in **repair**. Read `cat ~/cka-questions.txt` in the terminal.

## Q8 · RBAC

Create Role observe with one rule for get and list on core Pods only. Bind it to ServiceAccount audit via RoleBinding audit-read. Confirm Pod list and denied Secret read.

Check with `verifyexam cka-mock q8`.

Use **Check** or `verifyexam cka-mock q8` to grade this attempt. Test actual behavior separately. A matching policy can pass even if the network does not enforce it.

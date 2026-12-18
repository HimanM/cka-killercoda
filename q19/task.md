Work in **release-lab**. Read `cat ~/cka-questions.txt` in the terminal.

First run `cd ~/cka-mock/release`.

## Q19 · Render an overlay

Create drill/audit using ../base. Set namespace audit, prefix audit- and three replicas. Render to /tmp/audit.yaml. Keep nginx:1.29. Do not create the overlay namespace or modify the live release.

Check with `verifyexam cka-mock q19`.

Use **Check** or `verifyexam cka-mock q19` to grade this attempt. Test actual behavior separately. A matching policy can pass even if the network does not enforce it.

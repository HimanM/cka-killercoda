Work in **place**. Read `cat ~/cka-questions.txt` in the terminal.

## Q3 · Preferred anti-affinity

Give Deployment front a preferred Pod anti-affinity term of weight 100 against app=front in its namespace, on hostname. Retain two replicas. They must be allowed to share one worker.

Check with `verifyexam cka-mock q3`.

Use **Check** or `verifyexam cka-mock q3` to grade this attempt. Test actual behavior separately. A matching policy can pass even if the network does not enforce it.

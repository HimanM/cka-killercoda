Work in **place**. Read `cat ~/cka-questions.txt` in the terminal.

## Q1 · Node selector

Find the node running Pod cache and its hostname label. Add a nodeSelector for that hostname to Deployment index. Do not set nodeName or edit nodes.

Check with `verifyexam cka-mock q1`.

## Q2 · Required Pod affinity

Give Deployment near required Pod affinity for role=cache in its own namespace, using matchLabels and hostname topology. Do not hard-code a node.

Check with `verifyexam cka-mock q2`.

## Q3 · Preferred anti-affinity

Give Deployment front a preferred Pod anti-affinity term of weight 100 against app=front in its namespace, on hostname. Retain two replicas. They must be allowed to share one worker.

Check with `verifyexam cka-mock q3`.

## Q4 · Toleration

Add an Equal toleration to Deployment batch for dedicated=batch:NoSchedule. Do not create a taint.

Check with `verifyexam cka-mock q4`.

## Q5 · Topology spread

Add a hostname topology spread constraint to front with maxSkew 1, ScheduleAnyway and matchLabels app=front. Preserve the earlier anti-affinity when doing the whole set.

Check with `verifyexam cka-mock q5`.

Use **Check** or `verifyexam cka-mock 1` to grade this attempt. Test actual behavior separately. A matching policy can pass even if the network does not enforce it.

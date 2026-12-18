Work in **repair**. Read `cat ~/cka-questions.txt` in the terminal.

## Q6 · Service repair

Repair Service front in place. Keep its original cluster IP and type. Select only app=web and forward TCP 80 to numeric target 80. Test with a client.

Check with `verifyexam cka-mock q6`.

## Q7 · ConfigMap reference

Change mode ConfigMap key MODE to prod. Inject only that key as MODE into the nginx container of Deployment web via configMapKeyRef. No literal values. Verify the new environment.

Check with `verifyexam cka-mock q7`.

## Q8 · RBAC

Create Role observe with one rule for get and list on core Pods only. Bind it to ServiceAccount audit via RoleBinding audit-read. Confirm Pod list and denied Secret read.

Check with `verifyexam cka-mock q8`.

## Q9 · Web ingress

Create NetworkPolicy web-in for app=web. Permit ingress only from role=client Pods in this namespace on TCP 80. Use matchLabels. Leave egress untouched. Test good and bad clients.

Check with `verifyexam cka-mock q9`.

## Q10 · Container resources

Set CPU request 100m and memory limit 128Mi on the nginx container of web. Retain the previous MODE reference when doing the full set. Verify the rollout.

Check with `verifyexam cka-mock q10`.

Use **Check** or `verifyexam cka-mock 2` to grade this attempt. Test actual behavior separately. A matching policy can pass even if the network does not enforce it.

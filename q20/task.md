Work in **release-lab**. Read `cat ~/cka-questions.txt` in the terminal.

First run `cd ~/cka-mock/release`.

## Q20 · Draft an HPA

Save an autoscaling/v2 HPA for Deployment beacon as /tmp/beacon-hpa.yaml. Name it beacon in release-lab. Use 2 to 7 replicas, CPU utilization 65% and scale-down stabilization 120 seconds. Validate without installing. Explain the missing CPU request.

Check with `verifyexam cka-mock q20`.

Use **Check** or `verifyexam cka-mock q20` to grade this attempt. Test actual behavior separately. A matching policy can pass even if the network does not enforce it.

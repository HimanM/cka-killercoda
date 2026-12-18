## P15 · Keep the replica count during an upgrade

Install the P13 chart as pilot in ops with two replicas and nginx:1.28. Upgrade only the image to nginx:1.29. The values file will be unavailable during the upgrade. Do not change the replica count.

Use ~/cka-mock/release. Keep the same release through revision 2.

Select **Check** after solving. For details run `verifyexam P15`. Read the prompt again with `cat ~/P15.txt`. Verify runtime behavior separately.

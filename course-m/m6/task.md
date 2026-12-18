## m6 · Timed case 06

The shop/web Deployment has two replicas and no CPU requests. Set 200m per nginx container. Configure scaling from 2 to 6 at 60% average CPU and delay scale-down with a 300-second stabilization window.

Name the HPA web. Check runtime metrics separately. Wait for both web replicas and check for CPU metrics. Leave the metrics system unchanged.

Select **Check** after solving. For details run `verifyexam m6`. Read the prompt again with `cat ~/m6.txt`. Verify runtime behavior separately.

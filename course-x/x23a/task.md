## X23a · Startup failures and blocked maintenance

A   A new version needs 95 seconds to start. Liveness kills it after 30 seconds. Under spec.template.spec.containers, add a startup probe for /started on 8080 with a nominal two-minute allowance. Preserve the running-state checks.

Repair Deployment api. The grader checks the probe configuration. This nginx stand-in serves the existing root checks only.

Select **Check** after solving. For details run `verifyexam X23a`. Read the prompt again with `cat ~/X23a.txt`. Verify runtime behavior separately.

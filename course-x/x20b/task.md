## X20b · Stop a bad rollout and pause a good one

B   Update the nginx image to 1.28 and add MODE=blue. Trigger a single rollout after reviewing both changes. Assume the Deployment is initially healthy and unpaused.

Edit Deployment web and resume the rollout.

Select **Check** after solving. For details run `verifyexam X20b`. Read the prompt again with `cat ~/X20b.txt`. Verify runtime behavior separately.

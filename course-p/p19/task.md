## P19 · A harmless label breaks an upgrade

Install the P18 overlay on a disposable cluster. Change COLOR to green. A second edit sets includeSelectors to true and the Deployment update fails. Keep the original Deployment UID and preserve team=orders on its Pods.

**Written exercise.** Plan the repair without changing this host. Answer the checkpoint below.

Which field makes the existing Deployment reject a new selector? Give its path beginning with spec

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/P19.answer`

Select **Check** after solving. For details run `verifyexam P19`. Read the prompt again with `cat ~/P19.txt`. Verify runtime behavior separately.

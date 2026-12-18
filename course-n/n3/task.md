## N3 · Expose an app on a fixed NodePort

Expose app=web Pods in shop on Service port 80 and node port 30081. The containers listen on 80. Preserve the existing internal Service by creating a separate one.

Create web-public. Keep web intact.

Select **Check** after solving. For details run `verifyexam N3`. Read the prompt again with `cat ~/N3.txt`. Verify runtime behavior separately.

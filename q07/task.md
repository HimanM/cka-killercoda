## q7 · Application repair

Change mode ConfigMap key MODE to prod. Inject only that key as MODE into the nginx container of Deployment web via configMapKeyRef. No literal values. Verify the new environment.

Keep the original web Deployment and clients. Verify the intended behavior in addition to the object.

Select **Check** after solving. For details run `verifyexam q7`. Read the prompt again with `cat ~/q7.txt`. Verify runtime behavior separately.

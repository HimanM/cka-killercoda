## W15 · Scale to zero from a queue metric

At idle, a worker should consume no replicas. At least one signal must remain measurable when there are no Pods. Use the existing queue-worker Deployment in shop and an adapter exposing queue_messages_ready.

**Written exercise.** Plan the repair without changing this host. Answer the checkpoint below.

Choose External for a metric outside Kubernetes. Give the metric name and minimum replica count

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/W15.answer`

Select **Check** after solving. For details run `verifyexam W15`. Read the prompt again with `cat ~/W15.txt`. Verify runtime behavior separately.

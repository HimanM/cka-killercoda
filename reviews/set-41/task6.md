## T19 · Diagnose an unhealthy etcd TLS client

etcdctl reports an unhealthy cluster. The final error says context deadline exceeded. The API still serves requests. Two clients used different certificate flags. Diagnose the inner errors before deciding whether data recovery is warranted.

**Written exercise.** Plan the repair without changing this host. Answer the checkpoint below.

Three etcdctl TLS flags for trusted CA, client certificate and private key

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/T19.answer`

Select **Check** after solving. For details run `verifyexam T19`. Read the prompt again with `cat ~/T19.txt`. Verify runtime behavior separately.

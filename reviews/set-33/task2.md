## N11 · Debug a Gateway from its status

The Gateway has an address. Requests return 404 through the proxy, but direct requests to the backend at /health succeed. The public URL must remain /api/health.

**Written exercise.** Plan the repair without changing this host. Answer the checkpoint below.

Which HTTP request header selects the virtual host and which route field lists names?

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/N11.answer`

Select **Check** after solving. For details run `verifyexam N11`. Read the prompt again with `cat ~/N11.txt`. Verify runtime behavior separately.

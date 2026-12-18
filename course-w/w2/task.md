## W2 · Deliver configuration without leaks

Set MODE=prod from a ConfigMap and API_TOKEN from a file-backed Secret in container app of shop/checkout. Rotate the configuration later without printing the token.

Use ~/token instead of /opt/lab/token. Create settings and api-key. Check the initial prod state before rotating.

Select **Check** after solving. For details run `verifyexam W2`. Read the prompt again with `cat ~/W2.txt`. Verify runtime behavior separately.

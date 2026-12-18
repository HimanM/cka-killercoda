## m15 · Timed case 15

From tools/probe only api.shop resolves. Repair HEALTH_URL in tools/probe-client to use the full /health URL. Verify HTTP from probe. Keep CoreDNS unchanged.

Check the new Deployment template and make the HTTP call from probe. Wait for api, probe and probe-client. There is no api Service in tools. Read HEALTH_URL before editing.

Select **Check** after solving. For details run `verifyexam m15`. Read the prompt again with `cat ~/m15.txt`. Verify runtime behavior separately.

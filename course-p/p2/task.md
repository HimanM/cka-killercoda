## P2 · Argo CD without duplicate CRDs

Existing Argo CD CRDs are managed by another team. Render argo/argo-cd chart 10.20.12 as fleet in ops at /tmp/fleet.yaml. Exclude all CRDs. Do not install the release.

Use the specified chart version. This check inspects the rendered file only.

Select **Check** after solving. For details run `verifyexam P2`. Read the prompt again with `cat ~/P2.txt`. Verify runtime behavior separately.

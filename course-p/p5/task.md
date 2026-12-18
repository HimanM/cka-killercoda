## P5 · Patch one container and generate config

Extend the previous production overlay. Set a 200m CPU request for nginx and inject MODE=prod from a generated ConfigMap. Keep other containers and the shared base intact.

Work from ~/cka-mock/05. Render to /tmp/prod.yaml. Set MODE from ConfigMap runtime.

Select **Check** after solving. For details run `verifyexam P5`. Read the prompt again with `cat ~/P5.txt`. Verify runtime behavior separately.

## P17 · Build a namespace-specific overlay

Use F2’s web Deployment and the base/kustomization.yaml from P4. Create west-web and a matching Service in dev. Add team=orders to the template, set HOST to the final Service name and read a generated ConfigMap. Keep base unchanged.

Work from ~/cka-mock/05. Name the overlay west. Put COLOR=blue in generated flags and import it via envFrom.

Select **Check** after solving. For details run `verifyexam P17`. Read the prompt again with `cat ~/P17.txt`. Verify runtime behavior separately.

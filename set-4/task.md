Work in **release-lab**. Read `cat ~/cka-questions.txt` in the terminal.

First run `cd ~/cka-mock/release`.

## Q16 · Helm install

Install ./agent as beacon using lab.yaml in release-lab. Override image.tag as the string 1.28. Confirm two replicas and nginx:1.28. Do not uninstall between questions.

Check with `verifyexam cka-mock q16`.

## Q17 · Helm upgrade

Upgrade beacon to nginx:1.29 using ./agent. Retain two replicas without passing lab.yaml again. Confirm that release revision two is deployed.

Check with `verifyexam cka-mock q17`.

## Q18 · Kustomize base

Save the manifest from beacon revision 2 as drill/base/app.yaml using helm get manifest. Add a kustomization.yaml referencing only app.yaml. Preserve original content, apart from whitespace and comments.

Check with `verifyexam cka-mock q18`.

## Q19 · Render an overlay

Create drill/audit using ../base. Set namespace audit, prefix audit- and three replicas. Render to /tmp/audit.yaml. Keep nginx:1.29. Do not create the overlay namespace or modify the live release.

Check with `verifyexam cka-mock q19`.

## Q20 · Draft an HPA

Save an autoscaling/v2 HPA for Deployment beacon as /tmp/beacon-hpa.yaml. Name it beacon in release-lab. Use 2 to 7 replicas, CPU utilization 65% and scale-down stabilization 120 seconds. Validate without installing. Explain the missing CPU request.

Check with `verifyexam cka-mock q20`.

Use **Check** or `verifyexam cka-mock 4` to grade this attempt. Test actual behavior separately. A matching policy can pass even if the network does not enforce it.

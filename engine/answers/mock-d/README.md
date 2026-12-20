# K15 · Answers D1 to D3  /  revision two

Start with `cd ~/cka-mock/release`. For q19 alone, create drill/audit first.

## 01   Install and read what Helm stored

```bash
helm install beacon ./agent -n release-lab -f lab.yaml \
  --set-string image.tag=1.28
helm get values beacon -n release-lab
helm get manifest beacon -n release-lab | grep -E 'replicas:|image:'
```

The values should include two replicas and the string tag 1.28. Check that the manifest actually uses both. A successful installation message alone cannot prove the chart consumed your values.

## 02   Reuse the earlier override

```bash
helm upgrade beacon ./agent -n release-lab --reuse-values \
  --set-string image.tag=1.29 --dry-run=client | grep -E 'replicas:|image:'
helm upgrade beacon ./agent -n release-lab --reuse-values \
  --set-string image.tag=1.29
helm history beacon -n release-lab
k -n release-lab get deploy beacon -o wide
```

Stop if the preview omits either target. The isolated lab recorded revision one as superseded and revision two as deployed. Both history rows showed APP VERSION 1.27. The live Deployment specified nginx:1.29 with two replicas.

## 03   Reuse the released manifest

```bash
mkdir -p drill/base drill/audit
helm get manifest beacon -n release-lab --revision 2 > drill/base/app.yaml
vi drill/base/kustomization.yaml
```

**drill/base/kustomization.yaml**

```yaml
apiVersion: kustomize.config.k8s.io/v1beta1
kind: Kustomization
resources:
  - app.yaml
```

```bash
k kustomize drill/base | grep -E 'namespace:|replicas:|image:'
```

> **Tip** Give one point per target and one per check. D1 requires the recorded initial values. D2 needs the correct revision and image. D3 must render the unmodified base. On a worker cluster verify the rollout separately.


# K16 · Answers D4 and D5  /  files only

## 04   A separate overlay

**drill/audit/kustomization.yaml**

```yaml
apiVersion: kustomize.config.k8s.io/v1beta1
kind: Kustomization
namespace: audit
namePrefix: audit-
resources:
  - ../base
replicas:
  - name: beacon
    count: 3
```

```bash
k kustomize drill/audit > /tmp/audit.yaml
grep -E 'namespace:|name:|replicas:|image:' /tmp/audit.yaml
k kustomize drill/base | grep -E 'namespace:|replicas:'
```

Expect audit-beacon, namespace audit, three replicas and nginx:1.29. The base remains in release-lab with two. A render requires no audit namespace.

## 05   Generate, edit and stop

```bash
k -n release-lab autoscale deploy beacon --min=2 --max=7 --cpu=65% \
  --dry-run=client -o yaml > /tmp/beacon-hpa.yaml
vi /tmp/beacon-hpa.yaml
```

Remove generated status. Insert the following under spec alongside metrics and scaleTargetRef. Keep the target name beacon.

**inside spec**

```yaml
  behavior:
    scaleDown:
      stabilizationWindowSeconds: 120
```

```bash
k apply --dry-run=server -f /tmp/beacon-hpa.yaml
k -n release-lab get hpa
k -n release-lab get deploy beacon -o yaml
```

The tested draft passed server validation. The namespace still contained no HPA. P13’s chart lacks a CPU request. A working utilization-based policy needs appropriate CPU requests on the relevant containers and working metrics.

> **Tip** For D4 score the rendered output and unchanged base. For D5 score the validated file and proof that it remains unapplied. Full marks across K15-K16 are ten. Do not install the overlay or modify the chart to earn extra points.

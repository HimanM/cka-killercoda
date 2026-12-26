In namespace `tls-lab`, Deployment `secure-site` mounts ConfigMap `secure-site-nginx` and TLS Secret `secure-site-tls`, and is exposed via ClusterIP Service `secure-site` on port `443`.

- Update ConfigMap `secure-site-nginx` so nginx accepts only `TLSv1.3` connections.
- Roll out Deployment `secure-site` so the running Pods use the updated TLS configuration.
- Add an entry to `/etc/hosts` mapping hostname `secure.lab` to the ClusterIP of Service `secure-site`.

Select **Check** when finished.

<details><summary>Tip</summary>

Editing a ConfigMap mounted via `subPath` does not update files inside running containers; trigger a Deployment rollout after saving the ConfigMap.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

ConfigMaps mounted with subPath do not receive automatic kubelet updates when the ConfigMap changes. Roll out the Deployment to reload nginx with TLSv1.3 only, then verify both accepted and rejected TLS versions.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **configmaps**. Choose [ConfigMaps](https://kubernetes.io/docs/concepts/configuration/configmap/), then use Ctrl+F for `subPath`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

**01   Update the nginx ConfigMap for TLSv1.3 only**

**secure-site-nginx.yaml**

```yaml
apiVersion: v1
kind: ConfigMap
metadata:
  name: secure-site-nginx
  namespace: tls-lab
data:
  nginx.conf: |
    events {}
    http {
        server {
            listen 443 ssl;
            server_name secure.lab;
            ssl_certificate /etc/nginx/tls/tls.crt;
            ssl_certificate_key /etc/nginx/tls/tls.key;
            ssl_protocols TLSv1.3;
            location / {
                return 200 "ok\n";
            }
        }
    }
```{{copy}}

```bash
kubectl apply -f secure-site-nginx.yaml
kubectl -n tls-lab rollout restart deploy/secure-site
kubectl -n tls-lab rollout status deploy/secure-site
```{{copy}}

**02   Map secure.lab in /etc/hosts and verify TLS versions**

```bash
SVC_IP=$(kubectl -n tls-lab get svc secure-site -o jsonpath='{.spec.clusterIP}')
echo "$SVC_IP secure.lab" | sudo tee -a /etc/hosts
curl -sk --max-time 5 --tlsv1.3 https://secure.lab/
curl -sk --max-time 5 --tls-max 1.2 https://secure.lab/
```{{copy}}

</details>

Terminal help: startexam help N34

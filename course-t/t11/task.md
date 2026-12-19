## T11 · An API that answers but cannot serve

Native two-node lab. On controlplane the local storage process fails after a configuration edit. Recover full API readiness. Preserve the original data, PKI and cka-proof/original. A known-good copy is in /root/cka-recovery.

Use the machines and files in this session. Inspect the current state before making changes.

Select **Check** after solving. For details run `verifyexam T11`. Read the prompt again with `cat ~/T11.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Inspect the newest exited etcd container. Compare the live manifest with the saved original.

</details>

<details><summary>Solution and commands</summary>

Inspect the local processes when the API cannot serve storage requests.

```bash
kubectl --request-timeout=9s get --raw=/readyz/etcd
crictl ps -a --name etcd
crictl logs CONTAINER_ID
cd /etc/kubernetes/manifests
diff -u /root/cka-recovery/etcd.yaml etcd.yaml
```{{copy}}

Use the newest failed etcd container ID. The unknown flag prevents startup. Confirm that only the data directory flag spelling changed. Preserve the directory and all certificates.

```bash
cp /root/cka-recovery/etcd.yaml etcd.yaml
crictl ps --name etcd
kubectl --request-timeout=9s get --raw=/readyz/etcd
kubectl --request-timeout=9s get --raw=/readyz
kubectl -n cka-proof get cm original -o yaml
kubectl get nodes
```{{copy}}

Allow a minute for reconciliation. Both probes must return ok. Check the original marker still holds state=before.

</details>

Terminal help: `startexam help T11`

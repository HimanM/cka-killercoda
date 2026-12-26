In namespace `dispatch`, Pod `relay` was deleted and recreated under the same name, and the prior incident archive is stored in `~/relay-before.uid` and `~/relay-before.log`:
- Save the old and current Pod UIDs in that order, one per line, in `~/relay.ids`.
- Save the original `ERROR` log line from `~/relay-before.log` in `~/relay.error`.

Leave the replacement Pod `relay` running.

Select **Check** when finished.

<details><summary>Tip</summary>

The name identifies an object in a namespace. The UID identifies one lifetime of that object. A restart count belongs to the current Pod.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Compare the UIDs before selecting a log source. Pod replacement breaks continuity of the container history. Use an archive tied to the old UID for the original error.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **logging architecture**. Choose [Logging Architecture](https://kubernetes.io/docs/concepts/cluster-administration/logging/), then use Ctrl+F for `cluster-level`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

**01   Check identity before selecting a log**

```bash
kubectl -n dispatch get pod relay -o wide
kubectl -n dispatch logs relay -c app
kubectl -n dispatch get pod relay -o custom-columns=UID:.metadata.uid
cat ~/relay-before.uid
```{{copy}}

The two UIDs differ. The replacement reports a ready queue and has no previous instance of app. The --previous flag asks for the previous terminated container within the same Pod. It cannot traverse the deletion boundary.

**02   Join the archive to the live identity**

```bash
cat ~/relay-before.uid > ~/relay.ids
kubectl -n dispatch get pod relay \
  -o jsonpath='{.metadata.uid}{"\n"}' >> ~/relay.ids
grep '^ERROR ' ~/relay-before.log > ~/relay.error
cat ~/relay.ids ~/relay.error
```{{copy}}

The lab saved the first Pod’s real log before removing it. On a production cluster, look for previously exported logs using the namespace, Pod UID, container and incident time. Without retained evidence, the Kubernetes API cannot reconstruct a deleted Pod’s log.

**Distinguish a Pod name from its UID**

Illustrative excerpt only. Read these fields in your own output. Do not apply this example.

```yaml
metadata:
  name: relay
  namespace: dispatch
  uid: 342ca4e3-5120-4197-b756-ec869ae45378
```

</details>

Terminal help: startexam help T32

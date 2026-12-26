In namespace `cka-proof`, confirm the original state on ConfigMap `original` and test Service `web` from Pod `probe`. Save the `state` value followed by the HTTP response body on separate lines in `~/proof.txt`.

Verify both nodes are `Ready` and both API and application evidence succeed.

---

**Two-node cluster.** Use the controlplane terminal. Setup stages the exercise on this disposable cluster. Wait for Ready before diagnosing it.

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

Install and verify the `Book` operator using the local files under `/opt/books`:
- Apply `/opt/books/crds.yaml` and wait for CRD `books.lab.example` (`Namespaced`) to reach condition `Established`.
- Install Helm chart `/opt/books/controller` as release `librarian` in existing namespace `tools`.
- Apply `/opt/books/sample.yaml` to create `Book` `atlas` in existing namespace `shop` at `1` replica and verify it owns the ready Deployment `atlas` in namespace `shop`.

Use `/opt/books/crds.yaml`, `/opt/books/controller`, and `/opt/books/sample.yaml`; namespaces `tools` and `shop` already exist.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

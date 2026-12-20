## D2 · Node selectors and node labels

### Place Pod shop/scanner only on nodes with disk=ssd and tier=compute. Do not pin the Pod to a node name or modify nodes.

Use both labels in the node selector. Pending is acceptable if no node qualifies.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

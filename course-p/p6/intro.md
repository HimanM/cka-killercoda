## P6 · Install an operator and prove it works

### Install the Book operator from the local files on controlplane. Establish the namespaced books.lab.example CRD, deploy the controller, then create the atlas Book in shop.

Use the supplied /opt/books/crds.yaml, /opt/books/controller Helm chart and /opt/books/sample.yaml. The tools and shop namespaces already exist. Install the release as librarian in tools. Leave the sample at one replica and verify the Book owns the ready shop/atlas Deployment.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

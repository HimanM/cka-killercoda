"""Unified dispatcher for standalone CKA, troubleshooting, storage, and networking scenarios."""
import scenarios_arch
import scenarios_net_storage
import scenarios_trouble
import scenarios_workloads

MODULES = (scenarios_arch, scenarios_workloads, scenarios_net_storage, scenarios_trouble)
IDS = [q for mod in MODULES for q in mod.IDS]
_OWNER = {q: mod for mod in MODULES for q in mod.IDS}


def setup(q, s):
    return _OWNER[q].setup(q, s)


def check(q, s):
    return _OWNER[q].check(q, s)

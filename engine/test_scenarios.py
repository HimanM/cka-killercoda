"""Offline unit tests for the 28 new standalone CKA, storage, networking, and troubleshooting scenarios."""
import json
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

ENGINE = Path(__file__).resolve().parent
sys.path.insert(0, str(ENGINE))

import scenarios
import scenarios_arch
import scenarios_workloads
import scenarios_net_storage
import scenarios_trouble


class TestScenarios(unittest.TestCase):
    def test_ids_registered_and_disjoint(self):
        self.assertEqual(len(scenarios.IDS), 27)
        self.assertEqual(len(set(scenarios.IDS)), 27)
        self.assertNotIn('G9', scenarios.IDS)
        import advanced
        import gateway
        for q in scenarios.IDS:
            self.assertIn(q, advanced.IDS)
        # Ensure gateway imports cleanly with G9 hook present
        self.assertTrue(callable(gateway.setup) and callable(gateway.check))

    def test_playground_refused_outside_killercoda(self):
        import native_control
        for mod, ids in (
            (scenarios_arch, ('A37', 'A38')),
            (scenarios_workloads, ('W38',)),
            (scenarios_trouble, ('T36', 'T42', 'T43')),
        ):
            for q in ids:
                with self.subTest(lab=q):
                    with patch.object(native_control, 'playground', return_value=False), \
                         patch.object(scenarios_arch, 'playground', return_value=False):
                        with self.assertRaises(RuntimeError):
                            mod.setup(q, {})

    def test_resource_parsers(self):
        self.assertEqual(scenarios_workloads.to_millicores('250m'), 250)
        self.assertEqual(scenarios_workloads.to_millicores('2'), 2000)
        self.assertEqual(scenarios_workloads.to_millicores('0.5'), 500)
        self.assertEqual(scenarios_workloads.to_mebibytes('1Gi'), 1024)
        self.assertEqual(scenarios_workloads.to_mebibytes('512Mi'), 512)
        self.assertEqual(scenarios_workloads.to_mebibytes('1024Ki'), 1)

    def test_a36_crd_and_subject_check(self):
        with TemporaryDirectory() as tmp:
            home = Path(tmp)
            with patch.object(scenarios_arch, 'HOME', home), \
                 patch.object(scenarios_arch, 'get', return_value={'metadata': {'name': 'ok'}}):
                self.assertFalse(scenarios_arch.check('A36', {}))
                (home / 'cert-manager-crds.txt').write_text(
                    'certificates.cert-manager.io\ncertificaterequests.cert-manager.io\n'
                    'issuers.cert-manager.io\nclusterissuers.cert-manager.io\n'
                )
                (home / 'cert-subject.txt').write_text(
                    'FIELD: subject <Object>\nFIELDS:\n  organizations\t<[]string>\n'
                )
                self.assertTrue(scenarios_arch.check('A36', {}))

    def test_f16_top_worker_check(self):
        pods_map = {f'worker-{c}': f'u-{c}' for c in 'abc'}
        pods_map['noise-burner'] = 'u-n'
        state = {'pods': pods_map}
        objs = {f'pod/{k}': {'metadata': {'uid': v}} for k, v in pods_map.items()}
        with patch.object(scenarios_arch, 'get', side_effect=lambda name, ns=None, optional=False: objs[name]):
            with patch.object(scenarios_arch, 'answer', return_value='worker-a'):
                self.assertFalse(scenarios_arch.check('F16', state))
            with patch.object(scenarios_arch, 'answer', return_value='worker-b'):
                self.assertTrue(scenarios_arch.check('F16', state))

    def test_d24_priorityclass_check(self):
        state = {'target': 999999, 'uid': 'd-1'}
        pc = {'value': 999999, 'globalDefault': False}
        dep = {
            'metadata': {'uid': 'd-1'},
            'spec': {'template': {'spec': {'priorityClassName': 'high-priority'}}},
        }
        rs = {'items': [{'metadata': {'uid': 'rs-1', 'ownerReferences': [{'uid': 'd-1'}]}}]}
        pods = {'items': [{'metadata': {'name': 'report-generator-1', 'ownerReferences': [{'uid': 'rs-1'}]},
                           'spec': {'priority': 999999}}]}
        objs = {'priorityclass/high-priority': pc, 'deploy/report-generator': dep, 'rs': rs, 'pods': pods}
        with patch.object(scenarios_workloads, 'get', side_effect=lambda name, ns=None, optional=False: objs[name]), \
             patch.object(scenarios_workloads, 'rolled', return_value=True), \
             patch.object(scenarios_workloads, 'ready', return_value=True):
            self.assertTrue(scenarios_workloads.check('D24', state))
            pc['globalDefault'] = True
            self.assertFalse(scenarios_workloads.check('D24', state))

    def test_n31_dns_answer_check(self):
        state = {
            'svc_uid': 's1', 'pod_uid': 'p1',
            'svc_ip': '10.96.0.55', 'pod_ip': '10.244.1.22',
            'svc_dns': 'backend-svc.dns-lab.svc.cluster.local',
            'pod_dns': '10-244-1-22.dns-lab.pod.cluster.local',
        }
        objs = {
            'svc/backend-svc': {'metadata': {'uid': 's1'}, 'spec': {'clusterIP': state['svc_ip']}},
            'pod/backend': {'metadata': {'uid': 'p1'}, 'status': {'podIP': state['pod_ip']}},
        }
        with TemporaryDirectory() as tmp:
            home = Path(tmp)
            fake_answer = lambda name: (home / name).read_text().strip() if (home / name).is_file() else ''
            with patch.object(scenarios_net_storage, 'answer', side_effect=fake_answer), \
                 patch.object(scenarios_net_storage, 'ready', return_value=True), \
                 patch.object(scenarios_net_storage, 'get', side_effect=lambda name, ns=None, optional=False: objs[name]):
                self.assertFalse(scenarios_net_storage.check('N31', state))
                (home / 'service-dns.txt').write_text(f"Name: {state['svc_dns']}\nAddress: {state['svc_ip']}\n")
                (home / 'pod-dns.txt').write_text(f"Name: {state['pod_dns']}\nAddress: {state['pod_ip']}\n")
                self.assertTrue(scenarios_net_storage.check('N31', state))

    def test_s18_sole_default_storageclass(self):
        state = {'context': 'ctx', 'cluster': 'clu'}
        items = [
            {'metadata': {'name': 'legacy-standard', 'annotations': {'storageclass.kubernetes.io/is-default-class': 'true'}},
             'provisioner': 'kubernetes.io/no-provisioner', 'volumeBindingMode': 'Immediate'},
            {'metadata': {'name': 'local-wait', 'annotations': {'storageclass.kubernetes.io/is-default-class': 'true'}},
             'provisioner': 'rancher.io/local-path', 'volumeBindingMode': 'WaitForFirstConsumer'},
        ]
        def fake_get(name, ns=None, optional=False):
            if name == 'ns/kube-system':
                return {'metadata': {'uid': 'clu'}}
            if name == 'sc':
                return {'items': items}
            return next(x for x in items if 'sc/' + x['metadata']['name'] == name)
        with patch.object(scenarios_net_storage, 'k', return_value='ctx'), \
             patch.object(scenarios_net_storage, 'get', side_effect=fake_get):
            self.assertFalse(scenarios_net_storage.check('S18', state))
            items[0]['metadata']['annotations']['storageclass.kubernetes.io/is-default-class'] = 'false'
            self.assertTrue(scenarios_net_storage.check('S18', state))

    def test_t37_memory_request_check(self):
        state = {'uid': 'a-1'}
        dep = {
            'metadata': {'uid': 'a-1'},
            'spec': {'template': {'spec': {'containers': [
                {'image': 'nginx:1.27', 'resources': {'requests': {'memory': '64Gi'}}}
            ]}}},
        }
        with patch.object(scenarios_trouble, 'get', return_value=dep), \
             patch.object(scenarios_trouble, 'rolled', return_value=True):
            self.assertFalse(scenarios_trouble.check('T37', state))
            dep['spec']['template']['spec']['containers'][0]['resources']['requests']['memory'] = '128Mi'
            self.assertTrue(scenarios_trouble.check('T37', state))

    def test_t40_command_preservation_check(self):
        cmd = ['sh', '-c', 'test -s /etc/worker/app.conf && exec sleep 7200']
        state = {'uid': 'w-1', 'command': cmd}
        dep = {
            'metadata': {'uid': 'w-1'},
            'spec': {'template': {'spec': {'containers': [
                {'image': 'busybox:1.36', 'command': cmd}
            ]}}},
        }
        with patch.object(scenarios_trouble, 'get', return_value=dep), \
             patch.object(scenarios_trouble, 'rolled', return_value=True):
            self.assertTrue(scenarios_trouble.check('T40', state))
            dep['spec']['template']['spec']['containers'][0]['command'] = ['sleep', '7200']
            self.assertFalse(scenarios_trouble.check('T40', state))


if __name__ == '__main__':
    unittest.main()

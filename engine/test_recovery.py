"""Exercise manifest handling in temporary directories. No kubelet, API or etcd required."""
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase, main
from unittest.mock import patch
import native_control as native
import recovery


class TestRecovery(TestCase):
    def test_named_and_numeric_probe_targets(self):
        from maintenance import break_probes, probe_ports, PROBES
        for target in ('probe-port',6443):
            container={'ports':[{'name':'probe-port','containerPort':6443}]}
            raw='    - --secure-port=6443\n    ports:\n    - containerPort: 6443\n      name: probe-port\n'
            for probe in PROBES:
                container[probe]={'httpGet':{'port':target}}
                raw+=f'    {probe}:\n      httpGet:\n        port: {target}\n'
            self.assertEqual(probe_ports(container),[6443]*3)
            broken=break_probes(raw,container)
            self.assertEqual(broken.count('port: 6433'),3)
            self.assertIn('containerPort: 6443',broken)
            self.assertIn('--secure-port=6443',broken)
            container['startupProbe']['httpGet']['port']='missing'
            with self.assertRaises(RuntimeError):
                break_probes(raw,container)

    def setUp(self):
        tmp=TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.man=Path(tmp.name)/'manifests'
        self.rescue=Path(tmp.name)/'recovery'
        self.man.mkdir()
        self.rescue.mkdir()
        for mod in (native,recovery):
            for key,value in [('MAN',self.man),('RESCUE',self.rescue)]:
                mocked=patch.object(mod,key,value)
                mocked.start()
                self.addCleanup(mocked.stop)
        self.db=self.man/'etcd.yaml'
        self.original='- --data-dir=/var/lib/etcd\n'
        self.db.write_text(self.original)
        self.api=self.man/'kube-apiserver.yaml'
        self.flags='- --etcd-servers=https://127.0.0.1:2379\n- --etcd-cafile=/etc/kubernetes/pki/etcd/ca.crt\n'
        self.api.write_text(self.flags)

    def test_host_mount_evidence(self):
        import json
        state={'member':'old'}
        mount={'containerPath':'/var/lib/etcd','hostPath':'/var/lib/etcd-restored'}
        obj={'status':{'mounts':[mount],'state':'CONTAINER_RUNNING'}}
        with patch.object(recovery,'containers',return_value='new') as ids,patch.object(recovery,'call',side_effect=lambda *a:json.dumps(obj)):
            self.assertTrue(recovery.restored_mount(state))
            ids.return_value='old'
            self.assertFalse(recovery.restored_mount(state))
            ids.return_value='new'
            for path in ['/var/lib/etcd','/var/lib/etcd/','',None]:
                mount['hostPath']=path
                self.assertFalse(recovery.restored_mount(state))
            mount['hostPath']='/var/lib/etcd-restored'
            obj['status']['state']='CONTAINER_EXITED'
            self.assertFalse(recovery.restored_mount(state))

    def test_outside_playground(self):
        with patch.object(native,'playground',return_value=False):
            with self.assertRaises(RuntimeError):
                native.setup('T25',{})
        self.assertEqual(self.db.read_text(),self.original)

    def test_storage_faults_and_rollback(self):
        for q in ['T25','T11']:
            def fail(*args):
                if q=='T25':self.assertFalse(self.db.exists())
                else:self.assertIn('--data-dir-typo=',self.db.read_text())
                self.assertEqual((self.rescue/'etcd.yaml').read_text(),self.original)
                raise RuntimeError('startup timeout')
            with patch.object(native,'preflight'),patch.object(native,'until',side_effect=fail):
                with self.assertRaisesRegex(RuntimeError,'startup timeout'):
                    native.setup(q,{})
            self.assertEqual(self.db.read_text(),self.original)
            self.assertEqual(self.api.read_text(),self.flags)

    def test_api_faults_and_rollback(self):
        for q in recovery.API_IDS:
            def fail(*args):
                if q in ('T3','L8a'):self.assertFalse(self.api.exists())
                else:self.assertNotEqual(self.api.read_text(),self.flags)
                self.assertEqual((self.rescue/self.api.name).read_text(),self.flags)
                raise RuntimeError('startup timeout')
            with patch.object(recovery,'containers',return_value='original'),patch.object(recovery,'until',side_effect=fail):
                with self.assertRaisesRegex(RuntimeError,'startup timeout'):
                    recovery.static(q,{})
            self.assertEqual(self.api.read_text(),self.flags)
            self.assertEqual(self.db.read_text(),self.original)

if __name__=='__main__':main()

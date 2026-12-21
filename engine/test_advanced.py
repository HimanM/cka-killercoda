"""Grader regression tests using controlled Kubernetes responses. No network or host mutation."""
import copy
import unittest
from unittest.mock import patch
import advanced as a

class Checks(unittest.TestCase):
    def setUp(self):
        self.objects = {}
        self.state = {'uid':'original'}
        def read(name, ns=None, optional=False):
            if optional:
                return self.objects.get(name, {})
            return self.objects[name]
        for name, value in [('get',read), ('ready',lambda *args: True), ('rolled',lambda *args:True)]:
            mock=patch.object(a,name,value)
            mock.start()
            self.addCleanup(mock.stop)

    def test_binding_reason_is_independent_of_event_type(self):
        import evidence as e
        claim = {'metadata': {'uid': 'original'}}
        for kind in ('Normal', 'Warning'):
            with self.subTest(kind=kind), patch.object(e, 'k') as read:
                read.return_value = '{"items":[{"reason":"FailedBinding","type":"'+kind+'"}]}'
                self.assertTrue(e.has_event('vault', claim, 'FailedBinding'))
                read.assert_called_once_with('-n', 'vault', 'get', 'events', '--field-selector',
                                             'involvedObject.uid=original', '-o', 'json')
                self.assertFalse(e.has_event('vault', claim, 'FailedMount'))
                self.assertEqual(e.has_event('vault', claim, 'FailedBinding', 'Warning'), kind=='Warning')

    def test_local_storage_waits_for_worker_readiness(self):
        import evidence as e
        cp = {'metadata': {'labels': {e.HOST: 'cp', 'node-role.kubernetes.io/control-plane': ''}},
              'spec': {}, 'status': {'conditions': [{'type': 'Ready', 'status': 'True'}]}}
        worker = copy.deepcopy(cp)
        worker['metadata']['labels'] = {e.HOST: 'worker'}
        booting = copy.deepcopy(worker)
        booting['status']['conditions'][0]['status'] = 'False'
        cordoned = copy.deepcopy(worker)
        cordoned['spec']['unschedulable'] = True
        snapshots = [{'items': items} for items in ([cp], [cp, booting], [cp, cordoned], [cp, worker])]
        with patch.object(e, 'get', side_effect=snapshots), patch('workloads.time.sleep') as sleep:
            self.assertEqual(e.worker_hostname(), 'worker')
            self.assertEqual(sleep.call_count, 3)

    def test_shared_log_starts_with_two_separate_mounts(self):
        import workloads as w
        state={}
        with patch.object(w,'ns_init'), patch.object(w,'create') as create, \
                patch.object(w,'rolled',return_value=True), patch.object(w,'k',side_effect=['invoice','']):
            w.setup('L20a',state)
        create.assert_called_once()
        deploy=create.call_args.args[0]
        self.assertEqual(deploy['metadata']['name'],'logs')
        containers=deploy['spec']['template']['spec']['containers']
        self.assertEqual({c['name']:c['volumeMounts'][0]['name'] for c in containers},
                         {'writer':'shared','reader':'other'})
        self.assertEqual({c['name']:c['command'] for c in containers},state['commands'])

    def verify(self, code):
        try:
            return a.check(code,self.state)
        except (KeyError,IndexError,RuntimeError,ValueError,FileNotFoundError):
            return False

    def test_probes(self):
        for code, name, key, interval, timeout, fail in [
                ('W24','readinessProbe','httpGet',7,2,3),
                ('W25','livenessProbe','tcpSocket',9,2,4),
                ('W26','startupProbe','httpGet',4,1,10)]:
            with self.subTest(code=code):
                c=a.server()
                self.state.update(command=c['command'],ready=copy.deepcopy(c['readinessProbe']),edge='service')
                d=a.deploy('edge',[c],'studio')
                d['metadata']['uid']='original'
                self.objects.update({'deploy/edge':d,'svc/edge':{'metadata':{'uid':'service'}},
                    'endpointslices':{'items':[{'metadata':{'labels':{'kubernetes.io/service-name':'edge'}},'endpoints':[{'conditions':{'ready':True}}]}]},
                    'pods':{'items':[{'metadata':{'labels':{'app':'edge'}},'status':{'containerStatuses':[{'started':True}]}}]}})
                c['livenessProbe']=dict(httpGet=dict(path='/health',port=8080),periodSeconds=3,failureThreshold=2)
                self.assertFalse(self.verify(code))
                c[name]={key:dict(port=8080,**({'path':'/health'} if key=='httpGet' else {})),
                         'periodSeconds':interval,'failureThreshold':fail,'timeoutSeconds':timeout}
                self.assertTrue(self.verify(code))
                for f in ['periodSeconds','failureThreshold','timeoutSeconds']:
                    c[name][f]+=1
                    self.assertFalse(self.verify(code))
                    c[name][f]-=1
                c[name][key]['port']=9999
                self.assertFalse(self.verify(code))

    def test_stateful(self):
        sts={'metadata':{'uid':'original'},'spec':{'replicas':2,'updateStrategy':{'rollingUpdate':{'partition':1}}},
             'status':{'readyReplicas':2,'currentRevision':'new','updateRevision':'new'}}
        self.state.update(peers='svc',first='0')
        self.objects.update({'sts/ledger':sts,'svc/peers':{'metadata':{'uid':'svc'},'spec':{'selector':{'app':'old'}}}})
        for i in '01':
            self.objects['pod/ledger-'+i]={'metadata':{'uid':i},'status':{'podIP':'10.0.1.'+i}}
        with patch.object(a,'lookup',lambda ns,name:'10.0.1.'+name[7]):
            self.assertFalse(self.verify('W22'))
            self.objects['svc/peers']['spec']['selector']['app']='ledger'
            self.assertTrue(self.verify('W22'))
        with patch.object(a,'env',lambda name:'blue'):
            self.assertFalse(self.verify('W23'))
            sts['spec']['updateStrategy']['rollingUpdate']['partition']=0
            self.assertTrue(self.verify('W23'))
            sts['status']['currentRevision']='old'
            self.assertFalse(self.verify('W23'))

    def test_placement(self):
        self.state['cache']='same'
        d=a.deploy('reader',[a.container()],'placement')
        d['metadata']['uid']='original'
        ps=d['spec']['template']['spec']
        self.objects.update({'deploy/reader':d,'pod/cache':{'metadata':{'uid':'same'},'spec':{'nodeName':'node01'}},
                             'pods':{'items':[a.pod('a','placement',labels={'app':'reader'},nodeName='node01')]}})
        self.assertFalse(self.verify('D18'))
        ps['affinity']={'podAffinity':{a.REQUIRED:[dict(topologyKey=a.HOST,labelSelector={'matchLabels':{'role':'cache'}})]}}
        self.assertTrue(self.verify('D18'))
        self.objects['pod/cache']['spec']['nodeName']='controlplane'
        self.assertFalse(self.verify('D18'))
        ps.pop('affinity')
        ps.update(tolerations=[dict(operator='Exists',key=a.TAINT,effect='NoSchedule')],
                  topologySpreadConstraints=[dict(topologyKey=a.HOST,maxSkew=1,whenUnsatisfiable='DoNotSchedule',labelSelector={'matchLabels':{'app':'reader'}})])
        self.assertFalse(self.verify('D19'))
        self.objects['pods']['items']=[a.pod('r'+str(i),'placement',labels={'app':'reader'},nodeName=n)
                                      for i,n in enumerate(['node01','controlplane']*2)]
        self.assertTrue(self.verify('D19'))
        ps['topologySpreadConstraints'][0]['whenUnsatisfiable']='ScheduleAnyway'
        self.assertFalse(self.verify('D19'))

    def test_dns(self):
        self.state.update(orders='orders',dns='dns')
        self.objects.update({'svc/kube-dns':{'metadata':{'uid':'dns'},'spec':{'selector':{'app':'coredns'}}},
           'svc/orders':{'metadata':{'uid':'orders'},'spec':{'clusterIP':'10.0.0.4'}},
           'svc/kubernetes':{'spec':{'clusterIP':'10.0.0.1'}},'pod/client':{'metadata':{'uid':'original'}},
           'cm/coredns':{'data':{'Corefile':'kubernetes old.local'}}})
        with patch.object(a,'lookup',lambda ns,name:'10.0.0.4' if name.startswith('orders') else '10.0.0.1'),patch.object(a,'k',lambda *args:'ok'):
            self.assertFalse(self.verify('J33'))
            self.objects['cm/coredns']['data']['Corefile']='kubernetes cluster.local'
            self.assertTrue(self.verify('J33'))
            self.objects['svc/kube-dns']['spec']['selector']['app']='legacy'
            self.assertFalse(self.verify('J34'))
            self.objects['svc/kube-dns']['spec']['selector']['app']='coredns'
            self.assertTrue(self.verify('J34'))
            with patch.object(a,'k',lambda *args:'failed'):
                self.assertFalse(self.verify('J34'))

if __name__=='__main__':
    unittest.main()

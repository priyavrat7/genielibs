from unittest.mock import Mock
from pyats.topology import Device
from genie.libs.ops.igmp.iosxr.igmp import Igmp
from genie.libs.ops.igmp.iosxr.tests.igmp_output import IgmpOutput
from genie.libs.parser.iosxr.show_igmp import ShowIgmpInterface, ShowIgmpSummary, ShowIgmpGroupsDetail
from genie.libs.parser.iosxr.show_vrf import ShowVrfAllDetail

device = Device(name='aDevice')
device.os = 'iosxr'
device.mapping = {'cli': 'cli'}
device.connectionmgr.connections['cli'] = Mock(device=device)

igmp = Igmp(device=device)

# 'default' vrf has real igmp data (reusing the existing test fixture).
# 'zEmptyVRF' genuinely exists on the device (per show vrf all detail) but
# has zero igmp-enabled interfaces -- this is the exact condition from #186.
# Note: it's named starting with lowercase 'z' on purpose, so it sorts AFTER
# 'default' in the vrf loop -- that ordering is what actually triggers the
# crash (see the alphabetical-sort gotcha).
vrf_all_detail = {
    'zEmptyVRF': {
        'address_family': {'ipv4 unicast': {}},
        'description': 'not set',
        'interfaces': [],
        'vrf_mode': 'regular',
    }
}

igmp.maker.outputs[ShowVrfAllDetail] = {'': vrf_all_detail}
igmp.maker.outputs[ShowIgmpInterface] = {"{'vrf':''}": IgmpOutput.ShowIgmpInterface}
igmp.maker.outputs[ShowIgmpInterface]["{'vrf':'zEmptyVRF'}"] = {}
igmp.maker.outputs[ShowIgmpSummary] = {"{'vrf':''}": IgmpOutput.ShowIgmpSummary}
igmp.maker.outputs[ShowIgmpSummary]["{'vrf':'zEmptyVRF'}"] = {}
igmp.maker.outputs[ShowIgmpGroupsDetail] = {"{'vrf':''}": IgmpOutput.ShowIgmpGroupsDetail}
igmp.maker.outputs[ShowIgmpGroupsDetail]["{'vrf':'zEmptyVRF'}"] = {}

igmp.learn()
print('learn() succeeded, no crash:', igmp.info)

# Ran this file to reproduce the error:

""" priv@privbook genielibs {fix-igmp-vrf-keyerror}? $ python repro_186.py
Traceback (most recent call last):
  File "/Users/priv/Codes_On_Git/CiscoFork/genielibs/repro_186.py", line 38, in <module>
    igmp.learn()
    ~~~~~~~~~~^^
  File "/Users/priv/Codes_On_Git/CiscoFork/genielibs/pkgs/ops-pkg/src/genie/libs/ops/igmp/iosxr/igmp.py", line 201, in learn
    if 'interfaces' not in self.info['vrfs'][vrf]:
                           ~~~~~~~~~~~~~~~~~^^^^^
KeyError: 'zEmptyVRF' """
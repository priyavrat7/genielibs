from unittest.mock import Mock
from pyats.topology import Device

from genie.libs.ops.ntp.iosxe.ntp import Ntp as NtpIOSXE
from genie.libs.ops.ntp.iosxe.tests.ntp_output import NtpOutput as IOSXEOutput
from genie.libs.parser.iosxe.show_ntp import ShowNtpAssociations, ShowNtpStatus, ShowNtpConfig

from genie.libs.ops.ntp.nxos.ntp import Ntp as NtpNXOS
from genie.libs.ops.ntp.nxos.tests.ntp_output import NtpOutput as NXOSOutput
from genie.libs.parser.nxos.show_ntp import ShowNtpPeerStatus, ShowNtpPeers


def learn_iosxe():
    device = Device(name='iosxeDevice')
    device.os = 'iosxe'
    device.mapping = {'cli': 'cli'}
    device.connectionmgr.connections['cli'] = Mock(device=device)

    ntp = NtpIOSXE(device=device)
    ntp.maker.outputs[ShowNtpAssociations] = {"": IOSXEOutput.ShowNtpAssociations}
    ntp.maker.outputs[ShowNtpStatus] = {"": IOSXEOutput.ShowNtpStatus}
    ntp.maker.outputs[ShowNtpConfig] = {"": IOSXEOutput.ShowNtpConfig}
    ntp.learn()
    return ntp.info


def learn_nxos():
    device = Device(name='nxosDevice')
    device.os = 'nxos'
    device.mapping = {'cli': 'cli'}
    device.connectionmgr.connections['cli'] = Mock(device=device)

    ntp = NtpNXOS(device=device)
    ntp.maker.outputs[ShowNtpPeerStatus] = {"": NXOSOutput.ShowNtpPeerStatus}
    ntp.maker.outputs[ShowNtpPeers] = {"": NXOSOutput.ShowNtpPeers}
    ntp.learn()
    return ntp.info


def find_isconfigured_keys(info):
    for vrf, vrf_data in info['vrf'].items():
        for peer, peer_data in vrf_data.get('associations', {}).get('address', {}).items():
            for mode, mode_data in peer_data.get('local_mode', {}).items():
                for key in mode_data.get('isconfigured', {}).keys():
                    print(f"  vrf={vrf} peer={peer} mode={mode} -> key={key!r} type={type(key)}")


print("IOS-XE isconfigured keys:")
find_isconfigured_keys(learn_iosxe())

print("\nNXOS isconfigured keys:")
find_isconfigured_keys(learn_nxos())

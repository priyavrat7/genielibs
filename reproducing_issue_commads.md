priv@privbook genielibs {bug-197-repro}? $ history
 1015  git checout -b bug-197-repro cisco/main
 1016  git checkout -b bug-197-repro cisco/main
 1017  python3 -m venv .venv
 1018  source .venv/bin/activate
 1019  python -m pip install --upgrade pip
 1020  which python
 1021  which pip
 1022  echo $VIRTUAL_ENV
 1023  pip install  genie genie.libs.parser
 1024  pip install -e pkgs/ops-pkg
 1025  nano repro.py
 1026  python repro.py
 1027  which python\necho $VIRTUAL_ENV
 1028  pip install "pyats[library]"
 1029  python repro.py


 Output:
 priv@privbook genielibs {bug-197-repro}? $ python repro.py             
IOS-XE isconfigured keys:
  vrf=default peer=10.16.2.2 mode=client -> key=True type=<class 'bool'>
  vrf=default peer=10.4.1.1 mode=client -> key=True type=<class 'bool'>
  vrf=default peer=127.127.1.1 mode=client -> key=False type=<class 'bool'>

NXOS isconfigured keys:
  vrf=VRF1 peer=10.64.4.4 mode=client -> key='True' type=<class 'str'>
  vrf=default peer=10.100.5.5 mode=client -> key='True' type=<class 'str'>
  vrf=default peer=10.16.2.2 mode=client -> key='True' type=<class 'str'>
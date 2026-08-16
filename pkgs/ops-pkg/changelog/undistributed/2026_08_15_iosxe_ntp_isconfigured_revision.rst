--------------------------------------------------------------------------------
                                Fix
--------------------------------------------------------------------------------
* iosxe
    * Modified:
        * Ntp
            * Added revision 1 for learn("ntp") to fix isconfigured being returned as a bool instead of a str, to match nxos behavior

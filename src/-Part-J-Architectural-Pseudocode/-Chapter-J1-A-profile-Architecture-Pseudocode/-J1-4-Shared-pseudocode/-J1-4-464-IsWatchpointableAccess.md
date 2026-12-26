##### ​J1.4.464 IsWatchpointableAccess

##### J1.4.464 IsWatchpointableAccess

<div>

    // IsWatchpointableAccess()
    // ========================
    // Return TRUE if access should be checked for watchpoints.
    func IsWatchpointableAccess(accdesc : AccessDescriptor) => boolean
    begin
        return (!(accdesc.acctype IN {AccessType_IFETCH,
                                      AccessType_TTW,
                                      AccessType_DC,
                                      AccessType_IC,
                                      AccessType_SPE,
                                      AccessType_TRBE,
                                      AccessType_AT}) ||
                (accdesc.acctype == AccessType_DC &&
                 accdesc.cacheop == CacheOp_Invalidate &&
                 (!UsingAArch32() || (ImpDefBool(“DCIMVAC generates watchpoint”)))));
    end;

</div>

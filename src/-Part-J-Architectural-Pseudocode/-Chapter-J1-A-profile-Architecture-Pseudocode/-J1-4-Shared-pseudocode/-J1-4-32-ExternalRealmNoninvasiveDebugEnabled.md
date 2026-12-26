##### ​J1.4.32
ExternalRealmNoninvasiveDebugEnabled

##### J1.4.32 ExternalRealmNoninvasiveDebugEnabled

<div>

    // ExternalRealmNoninvasiveDebugEnabled()
    // ======================================
    // The definition of this function is IMPLEMENTATION DEFINED.
    // In the recommended interface, this function returns the state of the
    // (DBGEN AND RLPIDEN) signal.
    readonly func ExternalRealmNoninvasiveDebugEnabled() => boolean
    begin
        if !IsFeatureImplemented(FEAT_RME) then return FALSE; end;
        return ExternalRealmInvasiveDebugEnabled();
    end;

</div>

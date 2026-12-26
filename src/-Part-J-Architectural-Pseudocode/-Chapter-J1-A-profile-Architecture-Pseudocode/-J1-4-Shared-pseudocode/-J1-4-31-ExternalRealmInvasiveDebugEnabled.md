##### ​J1.4.31
ExternalRealmInvasiveDebugEnabled

##### J1.4.31 ExternalRealmInvasiveDebugEnabled

<div>

    // ExternalRealmInvasiveDebugEnabled()
    // ===================================
    // The definition of this function is IMPLEMENTATION DEFINED.
    // In the recommended interface, this function returns the state of the
    // (DBGEN AND RLPIDEN) signal.
    readonly func ExternalRealmInvasiveDebugEnabled() => boolean
    begin
        if !IsFeatureImplemented(FEAT_RME) then return FALSE; end;
        return ExternalInvasiveDebugEnabled() && RLPIDEN == HIGH;
    end;

</div>

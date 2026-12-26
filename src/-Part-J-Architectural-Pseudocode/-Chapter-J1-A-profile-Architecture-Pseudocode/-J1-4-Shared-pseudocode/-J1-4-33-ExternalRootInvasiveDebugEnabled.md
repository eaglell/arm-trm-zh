##### ​J1.4.33
ExternalRootInvasiveDebugEnabled

##### J1.4.33 ExternalRootInvasiveDebugEnabled

<div>

    // ExternalRootInvasiveDebugEnabled()
    // ==================================
    // The definition of this function is IMPLEMENTATION DEFINED.
    // In the recommended interface, this function returns the state of the
    // (DBGEN AND RLPIDEN AND RTPIDEN AND SPIDEN) signal when FEAT_SEL2 is implemented
    // and the (DBGEN AND RLPIDEN AND RTPIDEN) signal when FEAT_SEL2 is not implemented.
    readonly func ExternalRootInvasiveDebugEnabled() => boolean
    begin
        if !IsFeatureImplemented(FEAT_RME) then return FALSE; end;
        return (ExternalInvasiveDebugEnabled() &&
                (!IsFeatureImplemented(FEAT_SEL2) || ExternalSecureInvasiveDebugEnabled()) &&
                ExternalRealmInvasiveDebugEnabled() &&
                RTPIDEN == HIGH);
    end;

</div>

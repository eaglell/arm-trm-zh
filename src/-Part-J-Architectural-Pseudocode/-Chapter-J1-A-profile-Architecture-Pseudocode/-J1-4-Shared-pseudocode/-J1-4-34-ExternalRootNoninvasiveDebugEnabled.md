##### ​J1.4.34
ExternalRootNoninvasiveDebugEnabled

##### J1.4.34 ExternalRootNoninvasiveDebugEnabled

<div>

    // ExternalRootNoninvasiveDebugEnabled()
    // =====================================
    // The definition of this function is IMPLEMENTATION DEFINED.
    // In the recommended interface, this function returns the state of the
    // (DBGEN AND RLPIDEN AND SPIDEN AND RTPIDEN) signal.
    func ExternalRootNoninvasiveDebugEnabled() => boolean
    begin
        if !IsFeatureImplemented(FEAT_RME) then return FALSE; end;
        return ExternalRootInvasiveDebugEnabled();
    end;

</div>

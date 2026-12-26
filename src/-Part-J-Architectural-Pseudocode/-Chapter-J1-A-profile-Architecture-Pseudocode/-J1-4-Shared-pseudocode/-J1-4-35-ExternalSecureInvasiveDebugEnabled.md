##### ​J1.4.35
ExternalSecureInvasiveDebugEnabled

##### J1.4.35 ExternalSecureInvasiveDebugEnabled

<div>

    // ExternalSecureInvasiveDebugEnabled()
    // ====================================
    // The definition of this function is IMPLEMENTATION DEFINED.
    // In the recommended interface, this function returns the state of the (DBGEN AND SPIDEN) signal.
    // CoreSight allows asserting SPIDEN without also asserting DBGEN, but this is not recommended.
    readonly func ExternalSecureInvasiveDebugEnabled() => boolean
    begin
        if !HaveSecureState() then
            return IsFeatureImplemented(FEAT_RME) && RTPIDEN == HIGH;
        end;
        return ExternalInvasiveDebugEnabled() && SPIDEN == HIGH;
    end;

</div>

##### ​J1.4.36
ExternalSecureNoninvasiveDebugEnabled

##### J1.4.36 ExternalSecureNoninvasiveDebugEnabled

<div>

    // ExternalSecureNoninvasiveDebugEnabled()
    // =======================================
    // This function returns the value of ExternalSecureInvasiveDebugEnabled() when FEAT_Debugv8p4
    // is implemented. Otherwise, the definition of this function is IMPLEMENTATION DEFINED.
    // In the recommended interface, this function returns the state of the (DBGEN OR NIDEN) AND
    // (SPIDEN OR SPNIDEN) signal.
    readonly func ExternalSecureNoninvasiveDebugEnabled() => boolean
    begin
        if !HaveSecureState() then return FALSE; end;
        if !IsFeatureImplemented(FEAT_Debugv8p4) then
            return (ExternalNoninvasiveDebugEnabled() &&
                    (SPIDEN == HIGH || SPNIDEN == HIGH));
        else
            return ExternalSecureInvasiveDebugEnabled();
        end;
    end;

</div>

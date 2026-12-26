##### ​J1.4.30
ExternalNoninvasiveDebugEnabled

##### J1.4.30 ExternalNoninvasiveDebugEnabled

<div>

    // ExternalNoninvasiveDebugEnabled()
    // =================================
    // This function returns TRUE if the FEAT_Debugv8p4 is implemented.
    // Otherwise, this function is IMPLEMENTATION DEFINED, and, in the
    // recommended interface, ExternalNoninvasiveDebugEnabled returns
    // the state of the (DBGEN OR NIDEN) signal.
    readonly func ExternalNoninvasiveDebugEnabled() => boolean
    begin
        return (IsFeatureImplemented(FEAT_Debugv8p4) || ExternalInvasiveDebugEnabled() ||
                NIDEN == HIGH);
    end;

</div>

##### ​J1.4.28
ExternalInvasiveDebugEnabled

##### J1.4.28 ExternalInvasiveDebugEnabled

<div>

    // ExternalInvasiveDebugEnabled()
    // ==============================
    // The definition of this function is IMPLEMENTATION DEFINED.
    // In the recommended interface, this function returns the state of the DBGEN signal.
    readonly func ExternalInvasiveDebugEnabled() => boolean
    begin
        return DBGEN == HIGH;
    end;

</div>

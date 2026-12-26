##### ​J1.2.99 SPESampleAddContext

##### J1.2.99 SPESampleAddContext

<div>

    // SPESampleAddContext()
    // =====================
    // Save contexts to sample storage if appropriate.
    func SPESampleAddContext()
    begin
        if CollectContextIDR1() then
            SPESampleContextEL1      = CONTEXTIDR_EL1()[31:0];
            SPESampleContextEL1Valid = TRUE;
        end;
        if CollectContextIDR2() then
            SPESampleContextEL2      = CONTEXTIDR_EL2()[31:0];
            SPESampleContextEL2Valid = TRUE;
        end;
    end;

</div>

##### ​J1.2.577 GetSPSR_EL2_M4

##### J1.2.577 GetSPSR_EL2_M4

<div>

    // GetSPSR_EL2_M4()
    // ================
    // Query the SPSR_EL2.M[4] field.
    func GetSPSR_EL2_M4() => bit
    begin
        return SPSR_EL2().M[4];
    end;

</div>

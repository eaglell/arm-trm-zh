##### ​J1.2.578 GetSPSR_EL3_M4

##### J1.2.578 GetSPSR_EL3_M4

<div>

    // GetSPSR_EL3_M4()
    // ================
    // Query the SPSR_EL3.M[4] field.
    func GetSPSR_EL3_M4() => bit
    begin
        return SPSR_EL3().M[4];
    end;

</div>

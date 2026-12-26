##### ​J1.2.576 GetSPSR_EL1_M4

##### J1.2.576 GetSPSR_EL1_M4

<div>

    // GetSPSR_EL1_M4()
    // ================
    // Query the SPSR_EL1.M[4] field.
    func GetSPSR_EL1_M4() => bit
    begin
        return SPSR_EL1().M[4];
    end;

</div>

##### ​J1.2.481 GetPMBSR_EL2_FSC

##### J1.2.481 GetPMBSR_EL2_FSC

<div>

    // GetPMBSR_EL2_FSC()
    // ==================
    // Query the PMBSR_EL2.FSC field.
    func GetPMBSR_EL2_FSC() => bits(6)
    begin
        var FSC : bits(6);
        FSC = PMBSR_EL2()[5:0];
        return FSC;
    end;

</div>

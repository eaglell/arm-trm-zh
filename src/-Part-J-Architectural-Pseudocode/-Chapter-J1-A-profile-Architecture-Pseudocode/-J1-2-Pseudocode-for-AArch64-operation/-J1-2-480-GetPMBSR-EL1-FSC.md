##### ​J1.2.480 GetPMBSR_EL1_FSC

##### J1.2.480 GetPMBSR_EL1_FSC

<div>

    // GetPMBSR_EL1_FSC()
    // ==================
    // Query the PMBSR_EL1.FSC field.
    func GetPMBSR_EL1_FSC() => bits(6)
    begin
        var FSC : bits(6);
        FSC = PMBSR_EL1()[5:0];
        return FSC;
    end;

</div>

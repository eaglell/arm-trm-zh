##### ​J1.2.482 GetPMBSR_EL3_FSC

##### J1.2.482 GetPMBSR_EL3_FSC

<div>

    // GetPMBSR_EL3_FSC()
    // ==================
    // Query the PMBSR_EL3.FSC field.
    func GetPMBSR_EL3_FSC() => bits(6)
    begin
        var FSC : bits(6);
        FSC = PMBSR_EL3()[5:0];
        return FSC;
    end;

</div>

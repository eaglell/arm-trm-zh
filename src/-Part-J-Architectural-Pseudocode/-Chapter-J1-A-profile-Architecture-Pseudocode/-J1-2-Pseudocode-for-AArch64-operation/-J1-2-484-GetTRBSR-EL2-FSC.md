##### ​J1.2.484 GetTRBSR_EL2_FSC

##### J1.2.484 GetTRBSR_EL2_FSC

<div>

    // GetTRBSR_EL2_FSC()
    // ==================
    // Query the TRBSR_EL2.FSC field.
    func GetTRBSR_EL2_FSC() => bits(6)
    begin
        var FSC : bits(6);
        FSC = TRBSR_EL2()[5:0];
        return FSC;
    end;

</div>

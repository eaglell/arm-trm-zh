##### ​J1.2.483 GetTRBSR_EL1_FSC

##### J1.2.483 GetTRBSR_EL1_FSC

<div>

    // GetTRBSR_EL1_FSC()
    // ==================
    // Query the TRBSR_EL1.FSC field.
    func GetTRBSR_EL1_FSC() => bits(6)
    begin
        var FSC : bits(6);
        FSC = TRBSR_EL1()[5:0];
        return FSC;
    end;

</div>

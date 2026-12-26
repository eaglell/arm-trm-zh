##### ​J1.2.485 GetTRBSR_EL3_FSC

##### J1.2.485 GetTRBSR_EL3_FSC

<div>

    // GetTRBSR_EL3_FSC()
    // ==================
    // Query the TRBSR_EL3.FSC field.
    func GetTRBSR_EL3_FSC() => bits(6)
    begin
        var FSC : bits(6);
        FSC = TRBSR_EL3()[5:0];
        return FSC;
    end;

</div>

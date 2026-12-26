##### ​J1.2.479 GetPAR_EL1_F

##### J1.2.479 GetPAR_EL1_F

<div>

    // GetPAR_EL1_F()
    // ==============
    // Query the PAR_EL1.F field.
    func GetPAR_EL1_F() => bit
    begin
        var F : bit;
        F = PAR_EL1().F;
        return F;
    end;

</div>

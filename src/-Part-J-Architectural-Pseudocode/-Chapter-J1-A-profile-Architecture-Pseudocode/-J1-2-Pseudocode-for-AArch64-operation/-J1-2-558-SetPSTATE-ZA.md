##### ​J1.2.558 SetPSTATE_ZA

##### J1.2.558 SetPSTATE_ZA

<div>

    // SetPSTATE_ZA()
    // ==============
    func SetPSTATE_ZA(value : bit)
    begin
        if PSTATE.ZA != value then
            ResetSMEState(value);
            PSTATE.ZA = value;
        end;
    end;

</div>

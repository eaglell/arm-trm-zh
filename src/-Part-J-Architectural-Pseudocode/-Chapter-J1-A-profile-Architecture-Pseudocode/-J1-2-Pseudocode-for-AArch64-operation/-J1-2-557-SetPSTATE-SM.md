##### ​J1.2.557 SetPSTATE_SM

##### J1.2.557 SetPSTATE_SM

<div>

    // SetPSTATE_SM()
    // ==============
    func SetPSTATE_SM(value : bit)
    begin
        if PSTATE.SM != value then
            ResetSVEState();
            PSTATE.SM = value;
        end;
    end;

</div>

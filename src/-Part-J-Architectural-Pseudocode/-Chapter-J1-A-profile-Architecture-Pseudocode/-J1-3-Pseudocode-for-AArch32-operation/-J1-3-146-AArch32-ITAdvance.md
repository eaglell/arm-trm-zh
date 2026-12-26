##### ​J1.3.146 AArch32_ITAdvance

##### J1.3.146 AArch32_ITAdvance

<div>

    // AArch32_ITAdvance()
    // ===================
    func AArch32_ITAdvance()
    begin
        if PSTATE.IT[2:0] == ‘000’ then
            PSTATE.IT = ‘00000000’;
        else
            PSTATE.IT[4:0] = LSL(PSTATE.IT[4:0], 1);
        end;
        return;
    end;

</div>

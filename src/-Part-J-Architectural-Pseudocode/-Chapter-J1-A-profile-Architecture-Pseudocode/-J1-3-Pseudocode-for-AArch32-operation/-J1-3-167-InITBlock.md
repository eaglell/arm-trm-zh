##### ​J1.3.167 InITBlock

##### J1.3.167 InITBlock

<div>

    // InITBlock()
    // ===========
    func InITBlock() => boolean
    begin
        if CurrentInstrSet() == InstrSet_T32 then
            return PSTATE.IT[3:0] != ‘0000’;
        else
            return FALSE;
        end;
    end;

</div>

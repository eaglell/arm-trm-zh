##### ​J1.3.120 ALUWritePC

##### J1.3.120 ALUWritePC

<div>

    // ALUWritePC()
    // ============
    func ALUWritePC(address : bits(32))
    begin
        if CurrentInstrSet() == InstrSet_A32 then
            BXWritePC(address, BranchType_INDIR);
        else
            BranchWritePC(address, BranchType_INDIR);
        end;
    end;

</div>

##### ​J1.3.122 BranchWritePC

##### J1.3.122 BranchWritePC

<div>

    // BranchWritePC()
    // ===============
    func BranchWritePC(address_in : bits(32), branch_type : BranchType)
    begin
        var address : bits(32) = address_in;
        if CurrentInstrSet() == InstrSet_A32 then
            address[1:0] = ‘00’;
        else
            address[0] = ‘0’;
        end;
        let branch_conditional : boolean = CurrentCond() != ‘111x’;
        BranchTo{32}(address, branch_type, branch_conditional);
    end;

</div>

##### ​J1.3.128 LoadWritePC

##### J1.3.128 LoadWritePC

<div>

    // LoadWritePC()
    // =============
    func LoadWritePC(address : bits(32))
    begin
        BXWritePC(address, BranchType_INDIR);
    end;

</div>

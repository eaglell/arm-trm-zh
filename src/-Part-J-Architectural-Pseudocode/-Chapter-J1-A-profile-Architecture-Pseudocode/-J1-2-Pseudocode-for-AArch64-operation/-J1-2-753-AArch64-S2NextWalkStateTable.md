##### ​J1.2.753
AArch64_S2NextWalkStateTable

##### J1.2.753 AArch64_S2NextWalkStateTable

<div>

    // AArch64_S2NextWalkStateTable()
    // ==============================
    // Decode stage 2 table descriptor to transition to the next level
    func AArch64_S2NextWalkStateTable{N}(currentstate : TTWState, walkparams : S2TTWParams,
                                         descriptor : bits(N)) => TTWState
    begin
        var nextstate : TTWState;
        var tablebase : FullAddress;
        let skl : bits(2) = if walkparams.d128 == ‘1’ then descriptor[110:109] else ‘00’;
        tablebase.address = AArch64_NextTableBase{N}(descriptor, walkparams.d128, skl, walkparams.ds,
                                                     walkparams.tgx);
        tablebase.paspace = currentstate.baseaddress.paspace;
        nextstate.istable     = TRUE;
        if walkparams.d128 == ‘1’ then
            nextstate.level   = currentstate.level + UInt(skl) + 1;
        else
            nextstate.level   = currentstate.level + 1;
        end;
        nextstate.baseaddress = tablebase;
        nextstate.memattrs    = currentstate.memattrs;
        return nextstate;
    end;

</div>

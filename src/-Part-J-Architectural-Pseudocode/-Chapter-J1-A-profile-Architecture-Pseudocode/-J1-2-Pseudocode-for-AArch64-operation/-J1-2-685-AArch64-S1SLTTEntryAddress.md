##### ​J1.2.685
AArch64_S1SLTTEntryAddress

##### J1.2.685 AArch64_S1SLTTEntryAddress

<div>

    // AArch64_S1SLTTEntryAddress()
    // ============================
    // Compute the first stage 1 translation table descriptor address within the
    // table pointed to by the base at the start level
    func AArch64_S1SLTTEntryAddress(level : integer, walkparams : S1TTWParams,
                                    ia : bits(64), tablebase : FullAddress) => FullAddress
    begin
        let descsizelog2 : integer{} = if walkparams.d128 == ‘1’ then 4 else 3;
        let nstride : integer = 1;
        let start_level_lookup : boolean = TRUE;
        let (lsb, msb) = AArch64_TTEntryAddressBounds(level, walkparams.txsz, walkparams.tgx,
                                                      descsizelog2, start_level_lookup, nstride);
        let index : bits(NUM_PABITS) = ZeroExtend{NUM_PABITS}(ia[msb:lsb]::Zeros{descsizelog2});
        var descaddress : FullAddress;
        descaddress.address = tablebase.address OR index;
        descaddress.paspace = tablebase.paspace;
        return descaddress;
    end;

</div>

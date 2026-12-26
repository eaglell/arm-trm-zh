##### ​J1.2.688 AArch64_S1TTEntryAddress

##### J1.2.688 AArch64_S1TTEntryAddress

<div>

    // AArch64_S1TTEntryAddress()
    // ==========================
    // Compute translation table descriptor address within the table pointed to by
    // the table base
    func AArch64_S1TTEntryAddress{N}(level : integer, walkparams : S1TTWParams, skl : bits(2),
                                     ia : bits(64), tablebase : FullAddress,
                                     descriptor : bits(N)) => FullAddress
    begin
        let nstride : integer = if walkparams.d128 == ‘1’ then UInt(skl) + 1 else 1;
        let descsizelog2 : integer{} = if walkparams.d128 == ‘1’ then 4 else 3;
        let start_level_lookup : boolean = FALSE;
        let (lsb, msb) = AArch64_TTEntryAddressBounds(level, walkparams.txsz, walkparams.tgx,
                                                      descsizelog2, start_level_lookup, nstride);
        let index : bits(NUM_PABITS) = ZeroExtend{NUM_PABITS}(ia[msb:lsb]::Zeros{descsizelog2});
        var descaddress : FullAddress;
        descaddress.address = tablebase.address OR index;
        descaddress.paspace = tablebase.paspace;
        return descaddress;
    end;

</div>

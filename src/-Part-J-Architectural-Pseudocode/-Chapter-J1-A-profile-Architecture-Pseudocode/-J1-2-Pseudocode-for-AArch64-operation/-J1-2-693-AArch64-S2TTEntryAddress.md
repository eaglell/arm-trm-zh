##### ​J1.2.693 AArch64_S2TTEntryAddress

##### J1.2.693 AArch64_S2TTEntryAddress

<div>

    // AArch64_S2TTEntryAddress()
    // ==========================
    // Compute translation table descriptor address within the table pointed to by
    // the table base
    func AArch64_S2TTEntryAddress(level : integer, walkparams : S2TTWParams, skl :  bits(2),
                                  ipa :  bits(NUM_PABITS), tablebase : FullAddress) => FullAddress
    begin
        let nstride : integer = if walkparams.d128 == ‘1’ then UInt(skl) + 1 else 1;
        let descsizelog2 : integer{} = if walkparams.d128 == ‘1’ then 4 else 3;
        let start_level_lookup : boolean = FALSE;
        let (lsb, msb) = AArch64_TTEntryAddressBounds(level, walkparams.txsz, walkparams.tgx,
                                                      descsizelog2, start_level_lookup, nstride);
        let index : bits(NUM_PABITS) = ZeroExtend{NUM_PABITS}(ipa[msb:lsb]::Zeros{descsizelog2});
        var descaddress : FullAddress;
        descaddress.address = tablebase.address OR index;
        descaddress.paspace = tablebase.paspace;
        return descaddress;
    end;

</div>

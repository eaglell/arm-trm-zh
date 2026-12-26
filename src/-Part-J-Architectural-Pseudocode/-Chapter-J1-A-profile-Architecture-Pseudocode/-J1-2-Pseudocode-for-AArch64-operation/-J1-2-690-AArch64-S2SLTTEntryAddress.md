##### ​J1.2.690
AArch64_S2SLTTEntryAddress

##### J1.2.690 AArch64_S2SLTTEntryAddress

<div>

    // AArch64_S2SLTTEntryAddress()
    // ============================
    // Compute the first stage 2 translation table descriptor address within the
    // table pointed to by the base at the start level
    func AArch64_S2SLTTEntryAddress(walkparams : S2TTWParams, ipa : bits(NUM_PABITS),
                                    tablebase : FullAddress) => FullAddress
    begin
        let startlevel : integer   = AArch64_S2StartLevel(walkparams);
        let descsizelog2 : integer{} = if walkparams.d128 == ‘1’ then 4 else 3;
        let nstride : integer = 1;
        let start_level_lookup : boolean = TRUE;
        let (lsb, msb) = AArch64_TTEntryAddressBounds(startlevel, walkparams.txsz, walkparams.tgx,
                                                      descsizelog2, start_level_lookup, nstride);
        let index : bits(NUM_PABITS) = ZeroExtend{NUM_PABITS}(ipa[msb:lsb]::Zeros{descsizelog2});
        var descaddress : FullAddress;
        descaddress.address = tablebase.address OR index;
        descaddress.paspace = tablebase.paspace;
        return descaddress;
    end;

</div>

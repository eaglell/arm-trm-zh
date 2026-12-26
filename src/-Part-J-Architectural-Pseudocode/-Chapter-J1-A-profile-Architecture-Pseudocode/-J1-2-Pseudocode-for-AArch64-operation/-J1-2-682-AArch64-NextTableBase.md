##### ​J1.2.682 AArch64_NextTableBase

##### J1.2.682 AArch64_NextTableBase

<div>

    // AArch64_NextTableBase()
    // =======================
    // Extract the address embedded in a table descriptor pointing to the base of
    // the next level table of descriptors
    func AArch64_NextTableBase{N}(descriptor : bits(N), d128 : bit, skl : bits(2),
                                  ds : bit, tgx : TGx) => bits(NUM_PABITS)
    begin
        var tablebase : bits(NUM_PABITS) = Zeros{NUM_PABITS};
        let granulebits : AddressSize = TGxGranuleBits(tgx);
        var tablesize : integer;
        if d128 == ‘1’ then
            let descsizelog2 : integer = 4;
            let stride : integer = granulebits - descsizelog2;
            tablesize = stride*(1 + UInt(skl)) + descsizelog2;
        else
            tablesize = granulebits;
        end;
        case tgx of
            when TGx_4KB  => tablebase[47:12] = descriptor[47:12];
            when TGx_16KB => tablebase[47:14] = descriptor[47:14];
            when TGx_64KB => tablebase[47:16] = descriptor[47:16];
        end;
        tablebase = AlignDownP2{NUM_PABITS}(tablebase, tablesize as integer{0..NUM_PABITS});
        if d128 == ‘1’ then
            tablebase[55:48] = descriptor[55:48];
        elsif (tgx == TGx_64KB && (AArch64_PASize() >= 52 ||
                 ImpDefBool(“descriptor[15:12] for 64KB granule are OA[51:48]”))) then
            tablebase[51:48] = descriptor[15:12];
        elsif ds == ‘1’ then
            tablebase[51:48] = descriptor[9:8]::descriptor[49:48];
        end;
        return tablebase;
    end;

</div>

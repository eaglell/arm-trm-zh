##### ​J1.2.694
AArch64_TTEntryAddressBounds

##### J1.2.694 AArch64_TTEntryAddressBounds

<div>

    // AArch64_TTEntryAddressBounds()
    // ==============================
    // Calculate the input-address bounds used to index a translation table entry
    func AArch64_TTEntryAddressBounds(level : integer, txsz : bits(6), tgx : TGx,
                                      descsizelog2 : integer{3, 4}, start_level_lookup : boolean,
                                      nstride : integer) => (AddressSize, AddressSize)
    begin
        let iasize : AddressSize      = AArch64_IASize(txsz);
        let granulebits : AddressSize = TGxGranuleBits(tgx);
        let stride : integer{}        = granulebits - descsizelog2;
        let levels : integer          = FINAL_LEVEL - level;
        let lsb : AddressSize = (levels * stride + granulebits) as AddressSize;
        var msb : AddressSize;
        if start_level_lookup then
            msb = (iasize - 1) as AddressSize;
        else
            msb = ((lsb + (stride * nstride)) - 1) as AddressSize;
        end;
        return (lsb, msb);
    end;

</div>

##### ​J1.4.864 TranslationSize

##### J1.4.864 TranslationSize

<div>

    // TranslationSize()
    // =================
    // Compute the number of bits directly mapped from the input address
    // to the output address
    func TranslationSize(d128 : bit, tgx : TGx, level : integer) => AddressSize
    begin
        let granulebits : AddressSize = TGxGranuleBits(tgx);
        let descsizelog2 : integer{} = if d128 == ‘1’ then 4 else 3;
        let blockbits : integer   = (FINAL_LEVEL - level) * (granulebits - descsizelog2);
        return (granulebits + blockbits) as AddressSize;
    end;

</div>

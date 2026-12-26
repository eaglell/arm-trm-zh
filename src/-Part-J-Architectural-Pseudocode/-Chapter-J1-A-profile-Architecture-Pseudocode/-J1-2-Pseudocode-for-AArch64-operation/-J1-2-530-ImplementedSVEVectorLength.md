##### ​J1.2.530
ImplementedSVEVectorLength

##### J1.2.530 ImplementedSVEVectorLength

<div>

    // ImplementedSVEVectorLength()
    // ============================
    // Reduce SVE vector length to a supported value (power of two)
    readonly func ImplementedSVEVectorLength(nbits_in : integer) => VecLen
    begin
        let maxbits : integer = MaxImplementedVL();
        assert 128 <= maxbits && maxbits <= 2048 && IsPow2(maxbits);
        var nbits : integer = Min(nbits_in, maxbits);
        assert 128 <= nbits && nbits <= 2048 && AlignDownSize(nbits, 128) == nbits;
        while !IsPow2(nbits) looplimit 7 do
            nbits = nbits - 128;
        end;
        return nbits as VecLen;
    end;

</div>

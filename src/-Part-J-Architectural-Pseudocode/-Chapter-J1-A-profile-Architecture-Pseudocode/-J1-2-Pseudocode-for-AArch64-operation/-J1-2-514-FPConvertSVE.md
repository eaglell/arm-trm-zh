##### ​J1.2.514 FPConvertSVE

##### J1.2.514 FPConvertSVE

<div>

    // FPConvertSVE()
    // ==============
    func FPConvertSVE{M, N}(op : bits(N), fpcr_in : FPCR_Type, rounding : FPRounding) => bits(M)
    begin
        var fpcr : FPCR_Type = fpcr_in;
        fpcr.AHP = ‘0’;
        return FPConvert{M, N}(op, fpcr, rounding);
    end;
    // FPConvertSVE()
    // ==============
    func FPConvertSVE{M, N}(op : bits(N), fpcr_in : FPCR_Type) => bits(M)
    begin
        var fpcr : FPCR_Type = fpcr_in;
        fpcr.AHP = ‘0’;
        return FPConvert{M, N}(op, fpcr, FPRoundingMode(fpcr));
    end;

</div>

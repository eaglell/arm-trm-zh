##### ​J1.4.297 BFConvertFP8

##### J1.4.297 BFConvertFP8

<div>

    // BFConvertFP8()
    // ==============
    // Converts a BFloat16 OP to FP8 value.
    func BFConvertFP8(op_in : bits(16), fpcr : FPCR_Type, fpmr : FPMR_Type) => bits(8)
    begin
        let op : bits(32) = op_in :: Zeros{16};
        return FPConvertFP8{8, 32}(op, fpcr, fpmr);
    end;

</div>

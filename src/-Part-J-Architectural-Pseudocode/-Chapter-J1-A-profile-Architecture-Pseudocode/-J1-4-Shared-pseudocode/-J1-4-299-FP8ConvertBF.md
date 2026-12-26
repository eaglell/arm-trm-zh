##### ​J1.4.299 FP8ConvertBF

##### J1.4.299 FP8ConvertBF

<div>

    // FP8ConvertBF()
    // ==============
    // Converts an FP8 operand to BFloat16 value.
    func FP8ConvertBF(op : bits(8), issrc2 : boolean, fpcr : FPCR_Type, fpmr : FPMR_Type) => bits(16)
    begin
        let isbfloat16 : boolean = TRUE;
        let result : bits(32) = FP8ConvertFP{32}(op, issrc2, fpcr, fpmr, isbfloat16);
        return result[16+:16];
    end;

</div>

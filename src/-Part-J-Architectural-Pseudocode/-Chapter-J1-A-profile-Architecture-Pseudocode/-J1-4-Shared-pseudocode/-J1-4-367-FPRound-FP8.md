##### ​J1.4.367 FPRound_FP8

##### J1.4.367 FPRound_FP8

<div>

    // FPRound_FP8()
    // =============
    // Used by FP8 multiply-accumulate, dot product, and outer product instructions
    // which observe FPMR.OSM.
    func FPRound_FP8{N}(op : real, fpcr_in : FPCR_Type, rounding : FPRounding,
                        satoflo : boolean) => bits(N)
    begin
        var fpcr : FPCR_Type = fpcr_in;
        fpcr.AHP = ‘0’;
        let fpexc : boolean = FALSE;
        let isbfloat16 : boolean = FALSE;
        return FPRoundBase{N}(op, fpcr, rounding, isbfloat16, fpexc, satoflo);
    end;

</div>

##### ​J1.4.382 FPUnpack

##### J1.4.382 FPUnpack

<div>

    // FPUnpack()
    // ==========
    func FPUnpack{N}(fpval : bits(N), fpcr_in : FPCR_Type) => (FPType, bit, real)
    begin
        var fpcr : FPCR_Type = fpcr_in;
        fpcr.AHP = ‘0’;
        let fpexc : boolean = TRUE;   // Generate floating-point exceptions
        let (fp_type, sign, value) : (FPType, bit, real) = FPUnpackBase{N}(fpval, fpcr, fpexc);
        return (fp_type, sign, value);
    end;
    // FPUnpack()
    // ==========
    //
    // Used by data processing, int/fixed to FP and FP to int/fixed conversion instructions.
    // For half-precision data it ignores AHP, and observes FZ16.
    func FPUnpack{N}(fpval : bits(N), fpcr_in : FPCR_Type, fpexc : boolean) => (FPType, bit, real)
    begin
        var fpcr : FPCR_Type = fpcr_in;
        fpcr.AHP = ‘0’;
        let (fp_type, sign, value) : (FPType, bit, real) = FPUnpackBase{N}(fpval, fpcr, fpexc);
        return (fp_type, sign, value);
    end;

</div>

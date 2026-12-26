##### ​J1.4.384 FPUnpackCV

##### J1.4.384 FPUnpackCV

<div>

    // FPUnpackCV()
    // ============
    //
    // Used for FP to FP conversion instructions.
    // For half-precision data ignores FZ16 and observes AHP.
    func FPUnpackCV{N}(fpval : bits(N), fpcr_in : FPCR_Type) => (FPType, bit, real)
    begin
        var fpcr : FPCR_Type = fpcr_in;
        fpcr.FZ16 = ‘0’;
        let fpexc : boolean = TRUE;   // Generate floating-point exceptions
        let (fp_type, sign, value) : (FPType, bit, real) = FPUnpackBase{N}(fpval, fpcr, fpexc);
        return (fp_type, sign, value);
    end;

</div>

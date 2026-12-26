##### ​J1.4.282 BFMulAddH

##### J1.4.282 BFMulAddH

<div>

    // BFMulAddH()
    // ===========
    // Used by BFMLALB, BFMLALT, BFMLSLB and BFMLSLT instructions.
    func BFMulAddH(addend : bits(32), op1 : bits(16), op2 : bits(16), fpcr_in : FPCR_Type) => bits(32)
    begin
        let value1 : bits(32) = op1 :: Zeros{16};
        let value2 : bits(32) = op2 :: Zeros{16};
        var fpcr : FPCR_Type  = fpcr_in;
        let altfp : boolean   = IsFeatureImplemented(FEAT_AFP) && fpcr.AH == ‘1’;
        // When using alternative floating-point behavior, do not generate floating-point exceptions
        let fpexc : boolean   = !altfp;
        if altfp then fpcr.[FIZ, FZ] = ‘11’; end;                         // Flush denormal input and
                                                                          // output to zero
        if altfp then fpcr.RMode    = ‘00’; end;                          // Use RNE rounding mode
        return FPMulAdd{32}(addend, value1, value2, fpcr, fpexc);
    end;

</div>

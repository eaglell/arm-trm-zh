##### ​J1.4.353 FPProcessDenorm

##### J1.4.353 FPProcessDenorm

<div>

    // FPProcessDenorm()
    // =================
    // Handles denormal input in case of single-precision or double-precision
    // when using alternative floating-point mode.
    func FPProcessDenorm(fptype : FPType, N : integer, fpcr : FPCR_Type)
    begin
        let altfp : boolean = IsFeatureImplemented(FEAT_AFP) && !UsingAArch32() && fpcr.AH == ‘1’;
        if altfp && N != 16 && fptype == FPType_Denormal then
            FPProcessException(FPExc_InputDenorm, fpcr);
        end;
    end;

</div>

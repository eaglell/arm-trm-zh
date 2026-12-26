##### ​J1.4.355 FPProcessDenorms3

##### J1.4.355 FPProcessDenorms3

<div>

    // FPProcessDenorms3()
    // ===================
    // Handles denormal input in case of single-precision or double-precision
    // when using alternative floating-point mode.
    func FPProcessDenorms3(type1 : FPType, type2 : FPType, type3 : FPType, N : integer,
                           fpcr : FPCR_Type)
    begin
        let altfp : boolean = IsFeatureImplemented(FEAT_AFP) && !UsingAArch32() && fpcr.AH == ‘1’;
        if (altfp && N != 16 && (type1 == FPType_Denormal || type2 == FPType_Denormal ||
             type3 == FPType_Denormal)) then
            FPProcessException(FPExc_InputDenorm, fpcr);
        end;
    end;

</div>

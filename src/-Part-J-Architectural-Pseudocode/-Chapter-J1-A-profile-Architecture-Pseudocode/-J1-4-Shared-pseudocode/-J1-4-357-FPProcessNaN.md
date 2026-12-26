##### ​J1.4.357 FPProcessNaN

##### J1.4.357 FPProcessNaN

<div>

    // FPProcessNaN()
    // ==============
    func FPProcessNaN{N}(fptype : FPType, op : bits(N), fpcr : FPCR_Type) => bits(N)
    begin
        let fpexc : boolean = TRUE;   // Generate floating-point exceptions
        return FPProcessNaN{N}(fptype, op, fpcr, fpexc);
    end;
    // FPProcessNaN()
    // ==============
    // Handle NaN input operands, returning the operand or default NaN value
    // if fpcr.DN is selected. The ‘fpcr’ argument supplies the FPCR control bits.
    // The ‘fpexc’ argument controls the generation of exceptions, regardless of
    // whether ‘fptype’ is a signaling NaN or a quiet NaN.
    func FPProcessNaN{N}(fptype : FPType, op : bits(N), fpcr : FPCR_Type, fpexc : boolean) => bits(N)
    begin
        assert N IN {16, 32, 64};
        assert fptype IN {FPType_QNaN, FPType_SNaN};
        var topfrac : integer;
        case N of
            when 16 => topfrac =  9;
            when 32 => topfrac = 22;
            when 64 => topfrac = 51;
        end;
        var result : bits(N) = op;
        if fptype == FPType_SNaN then
            result[topfrac] = ‘1’;
            if fpexc then FPProcessException(FPExc_InvalidOp, fpcr); end;
        end;
        if fpcr.DN == ‘1’ then  // DefaultNaN requested
            result = FPDefaultNaN{N}(fpcr);
        end;
        return result;
    end;

</div>

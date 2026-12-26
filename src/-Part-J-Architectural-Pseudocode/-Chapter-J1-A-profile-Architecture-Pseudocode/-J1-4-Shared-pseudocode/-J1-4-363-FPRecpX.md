##### ​J1.4.363 FPRecpX

##### J1.4.363 FPRecpX

<div>

    // FPRecpX()
    // =========
    func FPRecpX{N}(op : bits(N), fpcr_in : FPCR_Type) => bits(N)
    begin
        assert N IN {16, 32, 64};
        var fpcr : FPCR_Type = fpcr_in;
        let isbfloat16 : boolean = FALSE;
        let (F, -) : FPBitsType = FPBits(N, isbfloat16);
        let E : integer{} = (N - F) - 1;
        var result : bits(N);
        var exp : bits(E);
        var max_exp : bits(E);
        let frac : bits(F) = Zeros{F};
        let altfp : boolean = IsFeatureImplemented(FEAT_AFP) && fpcr.AH == ‘1’;
        let fpexc : boolean = !altfp;             // Generate no floating-point exceptions
        if altfp then fpcr.[FIZ, FZ] = ‘11’; end; // Flush denormal input and output to zero
        let (fptype, sign, value) : (FPType, bit, real) = FPUnpack{N}(op, fpcr, fpexc);
        exp = op[F+:E];
        max_exp = Ones{E} - 1;
        if fptype == FPType_SNaN || fptype == FPType_QNaN then
            result = FPProcessNaN{N}(fptype, op, fpcr, fpexc);
        else
            if IsZero(exp) then                 // Zero and denormals
                result = ZeroExtend{N}(sign::max_exp::frac);
            else                                // Infinities and normals
                result = ZeroExtend{N}(sign::NOT(exp)::frac);
            end;
        end;
        return result;
    end;

</div>

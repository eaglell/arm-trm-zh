##### ​J1.4.351 FPNeg

##### J1.4.351 FPNeg

<div>

    // FPNeg()
    // =======
    func FPNeg{N}(op : bits(N), fpcr : FPCR_Type) => bits(N)
    begin
        assert N IN {16, 32, 64};
        if !UsingAArch32() && IsFeatureImplemented(FEAT_AFP) then
            if fpcr.AH == ‘1’ then
                let (fptype, -, -) : (FPType, bit, real) = FPUnpack{N}(op, fpcr, FALSE);
                if fptype IN {FPType_SNaN, FPType_QNaN} then
                    return op;        // When fpcr.AH=1, sign of NaN has no consequence
                end;
            end;
        end;
        return NOT(op[N-1]) :: op[N-2:0];
    end;

</div>

##### ​J1.4.313 FPAbs

##### J1.4.313 FPAbs

<div>

    // FPAbs()
    // =======
    func FPAbs{N}(op : bits(N), fpcr : FPCR_Type) => bits(N)
    begin
        assert N IN {16, 32, 64};
        if !UsingAArch32() && IsFeatureImplemented(FEAT_AFP) then
            if fpcr.AH == ‘1’ then
                let (fptype, -, -) : (FPType, bit, real) = FPUnpack{N}(op, fpcr, FALSE);
                if fptype IN {FPType_SNaN, FPType_QNaN} then
                    return op;       // When fpcr.AH=1, sign of NaN has no consequence
                end;
            end;
        end;
        return ‘0’ :: op[N-2:0];
    end;

</div>

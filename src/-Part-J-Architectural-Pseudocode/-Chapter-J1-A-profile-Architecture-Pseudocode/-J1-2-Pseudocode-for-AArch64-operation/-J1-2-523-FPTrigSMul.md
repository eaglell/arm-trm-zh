##### ​J1.2.523 FPTrigSMul

##### J1.2.523 FPTrigSMul

<div>

    // FPTrigSMul()
    // ============
    func FPTrigSMul{N}(op1 : bits(N), op2 : bits(N), fpcr : FPCR_Type) => bits(N)
    begin
        assert N IN {16, 32, 64};
        var result : bits(N) = FPMul{N}(op1, op1, fpcr);
        let fpexc : boolean = FALSE;
        let (fptype, sign, value) : (FPType, bit, real) = FPUnpack{N}(result, fpcr, fpexc);
        if ! fptype IN {FPType_QNaN, FPType_SNaN} then
            result[N-1] = op2[0];
        end;
        return result;
    end;

</div>

##### ​J1.2.521 FPTrigMAdd

##### J1.2.521 FPTrigMAdd

<div>

    // FPTrigMAdd()
    // ============
    func FPTrigMAdd{N}(x_in : integer, op1 : bits(N), op2_in : bits(N), fpcr : FPCR_Type) => bits(N)
    begin
        assert N IN {16, 32, 64};
        var coeff : bits(N);
        var op2 : bits(N) = op2_in;
        var x : integer = x_in;
        assert x >= 0;
        assert x < 8;
        if op2[N-1] == ‘1’ then
            x = x + 8;
        end;
        coeff = FPTrigMAddCoefficient{N}(x);
        // Safer to use EffectiveFPCR() in case the input fpcr argument
        // is modified as opposed to actual value of FPCR
        op2                    = FPAbs{N}(op2, EffectiveFPCR());
        let result : bits(N)   = FPMulAdd{N}(coeff, op1, op2, fpcr);
        return result;
    end;

</div>

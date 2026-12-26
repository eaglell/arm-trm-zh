##### ​J1.4.296 FixedToFP

##### J1.4.296 FixedToFP

<div>

    // FixedToFP()
    // ===========
    // Convert M-bit fixed point ‘op’ with FBITS fractional bits to
    // N-bit precision floating point, controlled by UNSIGNED and ROUNDING.
    func FixedToFP{N, M}(op : bits(M), fbits : integer, unsigned : boolean, fpcr : FPCR_Type,
                         rounding : FPRounding) => bits(N)
    begin
        assert N IN {16, 32, 64};
        assert M IN {8, 16, 32, 64};
        var result : bits(N);
        assert fbits >= 0;
        assert rounding != FPRounding_ODD;
        // Correct signed-ness
        let int_operand : integer{} = if unsigned then UInt(op) else SInt(op);
        // Scale by fractional bits and generate a real value
        let real_operand : real = Real(int_operand) / 2.0^fbits;
        if real_operand == 0.0 then
            result = FPZero{N}(‘0’);
        else
            result = FPRound{N}(real_operand, fpcr, rounding);
        end;
        return result;
    end;

</div>

##### ​J1.3.247 AArch32_GetS1TTWParams

##### J1.3.247 AArch32_GetS1TTWParams

<div>

    // AArch32_GetS1TTWParams()
    // ========================
    // Returns stage 1 translation table walk parameters from respective controlling
    // System registers.
    func AArch32_GetS1TTWParams(regime : Regime, va : bits(32)) => S1TTWParams
    begin
        var walkparams : S1TTWParams;
        case regime of
            when Regime_EL2  => walkparams = AArch32_S1TTWParamsEL2();
            when Regime_EL10 => walkparams = AArch32_S1TTWParamsEL10(va);
            when Regime_EL30 => walkparams = AArch32_S1TTWParamsEL30(va);
        end;
        return walkparams;
    end;

</div>

##### ​J1.2.757 AArch64_GetS1TTWParams

##### J1.2.757 AArch64_GetS1TTWParams

<div>

    // AArch64_GetS1TTWParams()
    // ========================
    // Returns stage 1 translation table walk parameters from respective controlling
    // System registers.
    readonly func AArch64_GetS1TTWParams(regime : Regime, ss : SecurityState,
                                         va : bits(64)) => S1TTWParams
    begin
        var walkparams : S1TTWParams;
        let varange : VARange = AArch64_GetVARange(va);
        case regime of
            when Regime_EL3  => walkparams = AArch64_S1TTWParamsEL3();
            when Regime_EL2  => walkparams = AArch64_S1TTWParamsEL2(ss);
            when Regime_EL20 => walkparams = AArch64_S1TTWParamsEL20(ss, varange);
            when Regime_EL10 => walkparams = AArch64_S1TTWParamsEL10(varange);
        end;
        return walkparams;
    end;

</div>

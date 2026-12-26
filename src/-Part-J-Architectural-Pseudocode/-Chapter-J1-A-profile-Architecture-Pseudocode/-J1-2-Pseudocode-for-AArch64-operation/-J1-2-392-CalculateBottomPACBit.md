##### ​J1.2.392 CalculateBottomPACBit

##### J1.2.392 CalculateBottomPACBit

<div>

    // CalculateBottomPACBit()
    // =======================
    readonly func CalculateBottomPACBit(top_bit : bit) => AddressSize
    begin
        var regime : Regime;
        var walkparams : S1TTWParams;
        var bottom_PAC_bit : AddressSize;
        regime = TranslationRegime(PSTATE.EL);
        let ss : SecurityState = CurrentSecurityState();
        walkparams             = AArch64_GetS1TTWParams(regime, ss, Replicate{64}(top_bit));
        bottom_PAC_bit         = ((64 - UInt(AArch64_PACEffectiveTxSZ(regime, walkparams)))
                                   as AddressSize);
        return bottom_PAC_bit;
    end;

</div>

##### ​J1.2.771 AArch64_S1EPD

##### J1.2.771 AArch64_S1EPD

<div>

    // AArch64_S1EPD()
    // ===============
    // Determine whether stage 1 translation table walk is allowed for the VA range
    func AArch64_S1EPD(regime : Regime, va : bits(64)) => bit
    begin
        assert HasUnprivileged(regime);
        let varange : VARange = AArch64_GetVARange(va);
        case regime of
            when Regime_EL20 =>
                return (if varange == VARange_LOWER then TCR_EL2().EPD0
                                                    else TCR_EL2().EPD1);
            when Regime_EL10 =>
                return (if varange == VARange_LOWER then TCR_EL1().EPD0
                                                    else TCR_EL1().EPD1);
        end;
    end;

</div>

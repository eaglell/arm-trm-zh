##### ​J1.2.29 EffectiveMDSELR_EL1_BANK

##### J1.2.29 EffectiveMDSELR_EL1_BANK

<div>

    // EffectiveMDSELR_EL1_BANK()
    // ==========================
    // Return the effective value of MDSELR_EL1.BANK.
    func EffectiveMDSELR_EL1_BANK() => bits(2)
    begin
        // If 16 or fewer breakpoints and 16 or fewer watchpoints are implemented,
        // then the field is RES0.
        if NUM_BREAKPOINTS <= 16 && NUM_WATCHPOINTS <= 16 then
            return ‘00’;
        end;
        // At EL3, the Effective value of this field is zero if MDCR_EL3.EBWE is 0.
        // At EL2, the Effective value is zero if the Effective value of MDCR_EL2.EBWE is 0.
        // That is, if either MDCR_EL3.EBWE is 0 or MDCR_EL2.EBWE is 0.
        // At EL1, the Effective value is zero if the Effective value of MDSCR_EL1.EMBWE is 0.
        // That is, if any of MDCR_EL3.EBWE, MDCR_EL2.EBWE, or MDSCR_EL1.EMBWE is 0.
        if ((HaveEL(EL3) && MDCR_EL3().EBWE == ‘0’) ||
              (PSTATE.EL != EL3 && EL2Enabled() && MDCR_EL2().EBWE == ‘0’) ||
              (PSTATE.EL == EL1 && MDSCR_EL1().EMBWE == ‘0’)) then
            return ‘00’;
        end;
        var bank : bits(2) = MDSELR_EL1().BANK;
        // Values are reserved depending on the number of breakpoints or watchpoints
        // implemented.
        if ((bank == ‘11’ && NUM_BREAKPOINTS <= 48 && NUM_WATCHPOINTS <= 48) ||
              (bank == ‘10’ && NUM_BREAKPOINTS <= 32 && NUM_WATCHPOINTS <= 32)) then
            // Reserved value
            (-, bank) = ConstrainUnpredictableBits{2}(Unpredictable_RESMDSELR);
            // The value returned by ConstrainUnpredictableBits must be a not-reserved value
        end;
        return bank;
    end;

</div>

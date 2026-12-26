##### ​J1.2.533 IsFullA64Enabled

##### J1.2.533 IsFullA64Enabled

<div>

    // IsFullA64Enabled()
    // ==================
    // Returns TRUE if full A64 is enabled in Streaming mode and FALSE otherwise.
    func IsFullA64Enabled() => boolean
    begin
        if !IsFeatureImplemented(FEAT_SME_FA64) then return FALSE; end;
        // Check if full A64 disabled in SMCR_EL1
        if PSTATE.EL IN {EL0, EL1} && !IsInHost() then
            // Check full A64 at EL0/EL1
            if SMCR_EL1().FA64 == ‘0’ then return FALSE; end;
        end;
        // Check if full A64 disabled in SMCR_EL2
        if PSTATE.EL IN {EL0, EL1, EL2} && EL2Enabled() then
            if SMCR_EL2().FA64 == ‘0’ then return FALSE; end;
        end;
        // Check if full A64 disabled in SMCR_EL3
        if HaveEL(EL3) then
            if SMCR_EL3().FA64 == ‘0’ then return FALSE; end;
        end;
        return TRUE;
    end;

</div>

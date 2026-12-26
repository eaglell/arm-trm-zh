##### ​J1.2.624 IsSCTLR2EL1Enabled

##### J1.2.624 IsSCTLR2EL1Enabled

<div>

    // IsSCTLR2EL1Enabled()
    // ====================
    // Returns TRUE if access to SCTLR2_EL1 register is enabled, and FALSE otherwise.
    // Indirect read of SCTLR2_EL1 returns 0 when access is not enabled.
    readonly func IsSCTLR2EL1Enabled() => boolean
    begin
        if !IsFeatureImplemented(FEAT_SCTLR2) then return FALSE; end;
        if HaveEL(EL3) && SCR_EL3().SCTLR2En == ‘0’ then
            return FALSE;
        elsif (EL2Enabled() && (!IsHCRXEL2Enabled() || HCRX_EL2().SCTLR2En == ‘0’)) then
            return FALSE;
        else
            return TRUE;
        end;
    end;

</div>

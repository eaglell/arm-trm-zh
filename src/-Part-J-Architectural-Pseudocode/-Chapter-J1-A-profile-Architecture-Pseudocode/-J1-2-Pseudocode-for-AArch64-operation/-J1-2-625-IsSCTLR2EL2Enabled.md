##### ​J1.2.625 IsSCTLR2EL2Enabled

##### J1.2.625 IsSCTLR2EL2Enabled

<div>

    // IsSCTLR2EL2Enabled()
    // ====================
    // Returns TRUE if access to SCTLR2_EL2 register is enabled, and FALSE otherwise.
    // Indirect read of SCTLR2_EL2 returns 0 when access is not enabled.
    readonly func IsSCTLR2EL2Enabled() => boolean
    begin
        if !IsFeatureImplemented(FEAT_SCTLR2) then return FALSE; end;
        if HaveEL(EL3) && SCR_EL3().SCTLR2En == ‘0’ then
            return FALSE;
        end;
        return EL2Enabled();
    end;

</div>

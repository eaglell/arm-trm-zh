##### ​J1.2.628 IsTCR2EL2Enabled

##### J1.2.628 IsTCR2EL2Enabled

<div>

    // IsTCR2EL2Enabled()
    // ==================
    // Returns TRUE if access to TCR2_EL2 register is enabled, and FALSE otherwise.
    // Indirect read of TCR2_EL2 returns 0 when access is not enabled.
    readonly func IsTCR2EL2Enabled() => boolean
    begin
        if !IsFeatureImplemented(FEAT_TCR2) then return FALSE; end;
        if HaveEL(EL3) && SCR_EL3().TCR2En == ‘0’ then
            return FALSE;
        end;
        return EL2Enabled();
    end;

</div>

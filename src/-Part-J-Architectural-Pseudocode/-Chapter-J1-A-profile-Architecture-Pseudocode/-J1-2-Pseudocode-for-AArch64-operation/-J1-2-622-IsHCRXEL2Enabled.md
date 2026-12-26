##### ​J1.2.622 IsHCRXEL2Enabled

##### J1.2.622 IsHCRXEL2Enabled

<div>

    // IsHCRXEL2Enabled()
    // ==================
    // Returns TRUE if access to HCRX_EL2 register is enabled, and FALSE otherwise.
    // Indirect read of HCRX_EL2 returns 0 when access is not enabled.
    readonly func IsHCRXEL2Enabled() => boolean
    begin
        if !IsFeatureImplemented(FEAT_HCX) then return FALSE; end;
        if ELUsingAArch32(EL2) then return FALSE; end;
        if HaveEL(EL3) && SCR_EL3().HXEn == ‘0’ then
            return FALSE;
        end;
        return EL2Enabled();
    end;

</div>

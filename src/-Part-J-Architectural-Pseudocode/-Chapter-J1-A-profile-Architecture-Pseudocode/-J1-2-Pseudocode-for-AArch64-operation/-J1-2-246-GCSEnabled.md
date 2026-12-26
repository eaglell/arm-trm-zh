##### ​J1.2.246 GCSEnabled

##### J1.2.246 GCSEnabled

<div>

    // GCSEnabled()
    // ============
    // Returns TRUE if the Guarded Control Stack is enabled at
    // the provided Exception level.
    func GCSEnabled(el : bits(2)) => boolean
    begin
        if UsingAArch32() then
            return FALSE;
        end;
        if HaveEL(EL3) && el != EL3 && SCR_EL3().GCSEn == ‘0’ then
            return FALSE;
        end;
        if (el IN {EL0, EL1} && EL2Enabled() && !ELIsInHost(EL0) &&
            (!IsHCRXEL2Enabled() || HCRX_EL2().GCSEn == ‘0’)) then
            return FALSE;
        end;
        return GCSPCRSelected(el);
    end;

</div>

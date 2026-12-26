##### ​J1.2.33
SelfHostedExtendedBPWPEnabled

##### J1.2.33 SelfHostedExtendedBPWPEnabled

<div>

    // SelfHostedExtendedBPWPEnabled()
    // ===============================
    // Returns TRUE if the extended breakpoints and watchpoints are enabled, and FALSE otherwise
    // from a self-hosted debug perspective.
    func SelfHostedExtendedBPWPEnabled() => boolean
    begin
        if NUM_BREAKPOINTS <= 16 && NUM_WATCHPOINTS <= 16 then
            return FALSE;
        end;
        if ((HaveEL(EL3) && MDCR_EL3().EBWE == ‘0’) ||
              (EL2Enabled() && MDCR_EL2().EBWE == ‘0’)) then
            return FALSE;
        end;
        return MDSCR_EL1().EMBWE == ‘1’;
    end;

</div>

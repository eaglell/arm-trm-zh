##### ​J1.4.604 IsSecureEL2Enabled

##### J1.4.604 IsSecureEL2Enabled

<div>

    // IsSecureEL2Enabled()
    // ====================
    // Returns TRUE if Secure EL2 is enabled, FALSE otherwise.
    readonly func IsSecureEL2Enabled() => boolean
    begin
        if HaveEL(EL2) && IsFeatureImplemented(FEAT_SEL2) then
            if HaveEL(EL3) then
                if !ELUsingAArch32(EL3) && SCR_EL3().EEL2 == ‘1’ then
                    return TRUE;
                else
                    return FALSE;
                end;
            else
                return SecureOnlyImplementation();
            end;
        else
            return FALSE;
        end;
    end;

</div>

##### ​J1.3.227 AArch32_EL2Enabled

##### J1.3.227 AArch32_EL2Enabled

<div>

    // AArch32_EL2Enabled()
    // ====================
    // When using VMSAv8-32, returns whether EL2 is enabled for the given Security State.
    func AArch32_EL2Enabled(ss : SecurityState) => boolean
    begin
        assert ELUsingAArch32(EL1);
        if ss == SS_Secure then
            if !(HaveEL(EL2) && IsFeatureImplemented(FEAT_SEL2)) then
                return FALSE;
            elsif HaveEL(EL3) then
                return SCR_EL3().EEL2 == ‘1’;
            else
                return SecureOnlyImplementation();
            end;
        else
            return HaveEL(EL2);
        end;
    end;

</div>

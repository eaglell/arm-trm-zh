##### ​J1.4.615 ELIsInHost

##### J1.4.615 ELIsInHost

<div>

    // ELIsInHost()
    // ============
    readonly func ELIsInHost(el : bits(2)) => boolean
    begin
        if !IsFeatureImplemented(FEAT_VHE) || ELUsingAArch32(EL2) then
            return FALSE;
        end;
        case el of
            when EL3 =>
                return FALSE;
            when EL2 =>
                return EL2Enabled() && EffectiveHCR_EL2_E2H() == ‘1’;
            when EL1 =>
                return FALSE;
            when EL0 =>
                return EL2Enabled() && EffectiveHCR_EL2_E2H()::HCR_EL2().TGE == ‘11’;
            otherwise =>
                unreachable;
        end;
    end;

</div>

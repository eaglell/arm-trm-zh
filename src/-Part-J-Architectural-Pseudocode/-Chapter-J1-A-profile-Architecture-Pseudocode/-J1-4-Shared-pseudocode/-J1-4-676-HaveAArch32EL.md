##### ​J1.4.676 HaveAArch32EL

##### J1.4.676 HaveAArch32EL

<div>

    // HaveAArch32EL()
    // ===============
    // Return TRUE if Exception level ‘el’ supports AArch32 in this implementation
    readonly func HaveAArch32EL(el : bits(2)) => boolean
    begin
        case el of
            when EL0 => return IsFeatureImplemented(FEAT_AA32EL0);
            when EL1 => return IsFeatureImplemented(FEAT_AA32EL1);
            when EL2 => return IsFeatureImplemented(FEAT_AA32EL2);
            when EL3 => return IsFeatureImplemented(FEAT_AA32EL3);
        end;
        return FALSE;
    end;

</div>

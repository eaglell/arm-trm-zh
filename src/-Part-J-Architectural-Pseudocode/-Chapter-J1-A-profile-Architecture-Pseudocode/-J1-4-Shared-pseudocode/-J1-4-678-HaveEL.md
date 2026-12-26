##### ​J1.4.678 HaveEL

##### J1.4.678 HaveEL

<div>

    // HaveEL()
    // ========
    // Return TRUE if Exception level ‘el’ is supported
    readonly func HaveEL(el : bits(2)) => boolean
    begin
        case el of
            when EL1, EL0 =>
                return TRUE;                         // EL1 and EL0 must exist
            when EL2 =>
                return IsFeatureImplemented(FEAT_AA64EL2) || IsFeatureImplemented(FEAT_AA32EL2);
            when EL3 =>
                return IsFeatureImplemented(FEAT_AA64EL3) || IsFeatureImplemented(FEAT_AA32EL3);
            otherwise =>
                unreachable;
        end;
    end;

</div>

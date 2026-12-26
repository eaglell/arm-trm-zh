##### ​J1.4.820 GPIValid

##### J1.4.820 GPIValid

<div>

    // GPIValid()
    // ==========
    // Returns whether a given value is a valid encoding for a GPI value
    readonly func GPIValid(gpi : bits(4)) => boolean
    begin
        case gpi of
            when GPT_NoAccess =>
                return TRUE;
            when GPT_NonSecureProtected =>
                return IsFeatureImplemented(FEAT_RME_GDI) && GPCCR_EL3().NSP == ‘1’;
            when GPT_SystemAgent =>
                return IsFeatureImplemented(FEAT_RME_GDI) && GPCCR_EL3().SA  == ‘1’;
            when GPT_NA6 =>
                return IsFeatureImplemented(FEAT_RME_GDI) && GPCCR_EL3().NA6 == ‘1’;
            when GPT_NA7 =>
                return IsFeatureImplemented(FEAT_RME_GDI) && GPCCR_EL3().NA7 == ‘1’;
            when GPT_Secure =>
                return IsFeatureImplemented(FEAT_SEL2);
            when GPT_NonSecure =>
                return TRUE;
            when GPT_Realm =>
                return TRUE;
            when GPT_Root =>
                return TRUE;
            when GPT_NonSecureOnly =>
                return IsFeatureImplemented(FEAT_RME_GPC2) && GPCCR_EL3().NSO == ‘1’;
            when GPT_Any =>
                return TRUE;
            otherwise =>
                return FALSE;
        end;
    end;

</div>

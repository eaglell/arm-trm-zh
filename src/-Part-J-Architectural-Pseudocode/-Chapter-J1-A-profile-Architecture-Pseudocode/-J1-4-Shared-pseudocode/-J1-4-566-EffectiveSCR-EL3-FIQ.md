##### ​J1.4.566 EffectiveSCR_EL3_FIQ

##### J1.4.566 EffectiveSCR_EL3_FIQ

<div>

    // EffectiveSCR_EL3_FIQ()
    // ======================
    // Returns the Effective value of SCR_EL3().FIQ.
    readonly func EffectiveSCR_EL3_FIQ() => bit
    begin
        if !HaveEL(EL3) || ELUsingAArch32(EL3) then
            return ‘0’;
        end;
        if IsFeatureImplemented(FEAT_GCIE) && IsFeatureImplemented(FEAT_EL3) then
            return ‘1’;
        end;
        return SCR_EL3().FIQ;
    end;

</div>

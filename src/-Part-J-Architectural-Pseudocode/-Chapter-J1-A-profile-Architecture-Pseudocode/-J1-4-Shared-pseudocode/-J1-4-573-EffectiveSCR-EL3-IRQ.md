##### ​J1.4.573 EffectiveSCR_EL3_IRQ

##### J1.4.573 EffectiveSCR_EL3_IRQ

<div>

    // EffectiveSCR_EL3_IRQ()
    // ======================
    // Returns the Effective value of SCR_EL3().IRQ.
    readonly func EffectiveSCR_EL3_IRQ() => bit
    begin
        if !HaveEL(EL3) || ELUsingAArch32(EL3) then
            return ‘0’;
        end;
        if IsFeatureImplemented(FEAT_GCIE) then
            return ‘0’;
        end;
        return SCR_EL3().IRQ;
    end;

</div>

##### ​J1.4.581 EffectiveSCR_EL3_RW

##### J1.4.581 EffectiveSCR_EL3_RW

<div>

    // EffectiveSCR_EL3_RW()
    // =====================
    // Returns the Effective value of SCR_EL3().RW.
    readonly func EffectiveSCR_EL3_RW() => bit
    begin
        if !HaveAArch64() then
            return ‘0’;
        end;
        if !HaveAArch32EL(EL2) && !HaveAArch32EL(EL1) then
            return ‘1’;
        end;
        if HaveAArch32EL(EL1) then
            if !HaveAArch32EL(EL2) && EffectiveSCR_EL3_NS() == ‘1’ then
                return ‘1’;
            end;
            if (IsFeatureImplemented(FEAT_SEL2) && SCR_EL3().EEL2 == ‘1’ &&
                  EffectiveSCR_EL3_NS() == ‘0’) then
                return ‘1’;
            end;
        end;
        return SCR_EL3().RW;
    end;

</div>

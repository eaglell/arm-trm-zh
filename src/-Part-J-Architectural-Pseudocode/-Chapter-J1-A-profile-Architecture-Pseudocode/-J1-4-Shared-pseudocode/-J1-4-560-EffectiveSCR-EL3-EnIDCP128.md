##### ​J1.4.560
EffectiveSCR_EL3_EnIDCP128

##### J1.4.560 EffectiveSCR_EL3_EnIDCP128

<div>

    // EffectiveSCR_EL3_EnIDCP128()
    // ============================
    // Returns the Effective value of SCR_EL3().EnIDCP128.
    readonly func EffectiveSCR_EL3_EnIDCP128() => bit
    begin
        assert IsFeatureImplemented(FEAT_SYSREG128);
        if !HaveEL(EL3) then return ‘1’; end;
        return SCR_EL3().EnIDCP128;
    end;

</div>

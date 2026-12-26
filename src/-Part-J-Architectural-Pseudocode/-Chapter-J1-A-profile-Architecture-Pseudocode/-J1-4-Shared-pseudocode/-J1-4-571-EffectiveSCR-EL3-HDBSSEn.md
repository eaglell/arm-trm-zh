##### ​J1.4.571 EffectiveSCR_EL3_HDBSSEn

##### J1.4.571 EffectiveSCR_EL3_HDBSSEn

<div>

    // EffectiveSCR_EL3_HDBSSEn()
    // ==========================
    // Returns the Effective value of SCR_EL3().HDBSSEn.
    readonly func EffectiveSCR_EL3_HDBSSEn() => bit
    begin
        assert IsFeatureImplemented(FEAT_HDBSS);
        if !HaveEL(EL3) then return ‘1’; end;
        return SCR_EL3().HDBSSEn;
    end;

</div>

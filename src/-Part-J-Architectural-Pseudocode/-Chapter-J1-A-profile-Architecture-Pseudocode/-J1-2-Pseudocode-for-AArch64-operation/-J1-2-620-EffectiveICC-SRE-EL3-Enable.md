##### ​J1.2.620
EffectiveICC_SRE_EL3_Enable

##### J1.2.620 EffectiveICC_SRE_EL3_Enable

<div>

    // EffectiveICC_SRE_EL3_Enable()
    // =============================
    // Returns the Effective value of ICC_SRE_EL3.Enable
    func EffectiveICC_SRE_EL3_Enable() => bit
    begin
        if IsFeatureImplemented(FEAT_GCIE) && HaveEL(EL2) then
            return ‘1’;
        end;
        return ICC_SRE_EL3().Enable;
    end;

</div>

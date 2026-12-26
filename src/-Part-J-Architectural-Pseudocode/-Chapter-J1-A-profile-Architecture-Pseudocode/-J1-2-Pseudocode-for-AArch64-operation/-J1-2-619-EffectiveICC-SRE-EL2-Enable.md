##### ​J1.2.619
EffectiveICC_SRE_EL2_Enable

##### J1.2.619 EffectiveICC_SRE_EL2_Enable

<div>

    // EffectiveICC_SRE_EL2_Enable()
    // =============================
    // Returns the Effective value of ICC_SRE_EL2.Enable
    func EffectiveICC_SRE_EL2_Enable() => bit
    begin
        if IsFeatureImplemented(FEAT_GCIE) then
            return ‘1’;
        end;
        if (ImpDefBool(“Treat ICC_SRE_EL2.SRE as RAO/WI”) &&
              ImpDefBool(“Treat ICC_SRE_EL2.Enable as RAO/WI”)) then
            return ‘1’;
        end;
        if ICC_SRE_EL2().SRE == ‘0’ then
            return ‘1’;
        end;
        return ICC_SRE_EL2().Enable;
    end;

</div>

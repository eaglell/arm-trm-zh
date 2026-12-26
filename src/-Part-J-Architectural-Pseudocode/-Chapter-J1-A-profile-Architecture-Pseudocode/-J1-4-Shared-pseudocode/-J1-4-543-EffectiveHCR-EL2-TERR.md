##### ​J1.4.543 EffectiveHCR_EL2_TERR

##### J1.4.543 EffectiveHCR_EL2_TERR

<div>

    // EffectiveHCR_EL2_TERR()
    // =======================
    // Returns the Effective value of HCR_EL2().TERR.
    readonly func EffectiveHCR_EL2_TERR() => bit
    begin
        assert IsFeatureImplemented(FEAT_RAS);
        if !EL2Enabled() then return ‘0’; end;
        assert !ELUsingAArch32(EL2);
        if (NUM_ERROR_RECORDS == 0 &&
               ImpDefBool(“HCR_EL2.TERR,SCR_EL3.TERR/TWERR=0 when ERRIDR_EL1.NUM==0”)) then
            return ‘0’;
        end;
        return HCR_EL2().TERR;
    end;

</div>

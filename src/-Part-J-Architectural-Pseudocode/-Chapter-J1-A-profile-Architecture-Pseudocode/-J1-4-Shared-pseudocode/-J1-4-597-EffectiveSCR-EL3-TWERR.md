##### ​J1.4.597 EffectiveSCR_EL3_TWERR

##### J1.4.597 EffectiveSCR_EL3_TWERR

<div>

    // EffectiveSCR_EL3_TWERR()
    // ========================
    // Returns the Effective value of SCR_EL3().TWERR.
    readonly func EffectiveSCR_EL3_TWERR() => bit
    begin
        assert IsFeatureImplemented(FEAT_RASv2);
        if !HaveEL(EL3) then return ‘0’; end;
        assert !ELUsingAArch32(EL3);
        if (NUM_ERROR_RECORDS == 0 &&
               ImpDefBool(“HCR_EL2.TERR,SCR_EL3.TERR/TWERR=0 when ERRIDR_EL1.NUM==0”)) then
            return ‘0’;
        end;
        return SCR_EL3().TWERR;
    end;

</div>

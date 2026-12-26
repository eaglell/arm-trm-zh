##### ​J1.4.588 EffectiveSCR_EL3_TERR

##### J1.4.588 EffectiveSCR_EL3_TERR

<div>

    // EffectiveSCR_EL3_TERR()
    // =======================
    // Returns the Effective value of SCR_EL3().TERR.
    readonly func EffectiveSCR_EL3_TERR() => bit
    begin
        assert IsFeatureImplemented(FEAT_RAS);
        if !HaveEL(EL3) then return ‘0’; end;
        assert !ELUsingAArch32(EL3);
        if (NUM_ERROR_RECORDS == 0 &&
               ImpDefBool(“HCR_EL2.TERR,SCR_EL3.TERR/TWERR=0 when ERRIDR_EL1.NUM==0”)) then
            return ‘0’;
        end;
        return SCR_EL3().TERR;
    end;

</div>

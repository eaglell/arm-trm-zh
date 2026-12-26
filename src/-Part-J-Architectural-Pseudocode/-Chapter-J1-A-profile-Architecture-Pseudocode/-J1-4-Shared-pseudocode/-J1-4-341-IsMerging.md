##### ​J1.4.341 IsMerging

##### J1.4.341 IsMerging

<div>

    // IsMerging()
    // ===========
    // Returns TRUE if the output elements other than the lowest are taken from
    // the register specified by the instruction.
    func IsMerging(fpcr : FPCR_Type) => boolean
    begin
        let nep : bit = (if IsFeatureImplemented(FEAT_SME) && PSTATE.SM == ‘1’ &&
                            !IsFullA64Enabled() then ‘0’ else fpcr.NEP);
        return IsFeatureImplemented(FEAT_AFP) && !UsingAArch32() && nep == ‘1’;
    end;

</div>

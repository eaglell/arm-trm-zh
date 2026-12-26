##### ​J1.4.732 PhysicalOffsetIsValid

##### J1.4.732 PhysicalOffsetIsValid

<div>

    // PhysicalOffsetIsValid()
    // =======================
    // Returns whether the Physical offset for the timestamp is valid
    func PhysicalOffsetIsValid() => boolean
    begin
        if !HaveAArch64() then
            return FALSE;
        elsif !HaveEL(EL2) || !IsFeatureImplemented(FEAT_ECV_POFF) then
            return FALSE;
        elsif HaveEL(EL3) && EffectiveSCR_EL3_NS() == ‘1’ && EffectiveSCR_EL3_RW() == ‘0’ then
            return FALSE;
        elsif HaveEL(EL3) && SCR_EL3().ECVEn == ‘0’ then
            return FALSE;
        elsif CNTHCTL_EL2().ECV == ‘0’ then
            return FALSE;
        else
            return TRUE;
        end;
    end;

</div>

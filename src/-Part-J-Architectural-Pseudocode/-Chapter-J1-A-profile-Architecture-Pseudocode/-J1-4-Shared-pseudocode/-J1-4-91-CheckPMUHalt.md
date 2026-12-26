##### ​J1.4.91 CheckPMUHalt

##### J1.4.91 CheckPMUHalt

<div>

    // CheckPMUHalt()
    // ==============
    func CheckPMUHalt()
    begin
        if !IsFeatureImplemented(FEAT_Debugv8p9) || !IsFeatureImplemented(FEAT_PMUv3p9) then
            return;
        end;
        // The request remains set until the condition is cleared.
        // For example, an interrupt handler or cross-triggered event handler clears
        // the overflow status flag by writing to PMOVSCLR_EL0
        let include_r1 : boolean = TRUE;
        let include_r2 : boolean = TRUE;
        let include_r3 : boolean = TRUE;
        let pmuhalt : boolean = CheckPMUOverflowCondition(PMUOverflowCondition_EDBGRQ,
                                                          include_r1, include_r2, include_r3);
        if pmuhalt && EDECR().PME == ‘1’ then
            ExternalDebugRequest();
        end;
    end;

</div>

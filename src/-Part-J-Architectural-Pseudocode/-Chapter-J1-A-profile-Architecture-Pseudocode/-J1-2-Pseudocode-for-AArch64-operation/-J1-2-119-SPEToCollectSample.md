##### ​J1.2.119 SPEToCollectSample

##### J1.2.119 SPEToCollectSample

<div>

    // SPEToCollectSample()
    // ====================
    // Returns TRUE if the instruction which is about the executed should be sampled, and FALSE
    // otherwise.
    func SPEToCollectSample() => boolean
    begin
        if IsZero(PMSICR_EL1().COUNT) then
            SPEResetSampleCounter();
        else
            PMSICR_EL1().COUNT = PMSICR_EL1().COUNT - 1;
            if IsZero(PMSICR_EL1().COUNT) then
                if PMSIRR_EL1().RND == ‘1’ && IsFeatureImplemented(FEAT_SPE_ERnd) then
                    PMSICR_EL1().ECOUNT = SPEGetRandomInterval();
                    return IsZero(PMSICR_EL1().ECOUNT);
                else
                    return TRUE;
                end;
            end;
        end;
        if (PMSIRR_EL1().RND == ‘1’ && IsFeatureImplemented(FEAT_SPE_ERnd) &&
              !IsZero(PMSICR_EL1().ECOUNT)) then
            PMSICR_EL1().ECOUNT = PMSICR_EL1().ECOUNT - 1;
            if IsZero(PMSICR_EL1().ECOUNT) then
                return TRUE;
            end;
        end;
        return FALSE;
    end;

</div>

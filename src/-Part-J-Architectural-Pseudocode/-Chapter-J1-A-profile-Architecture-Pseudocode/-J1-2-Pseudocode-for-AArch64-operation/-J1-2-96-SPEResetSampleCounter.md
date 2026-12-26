##### ​J1.2.96 SPEResetSampleCounter

##### J1.2.96 SPEResetSampleCounter

<div>

    // SPEResetSampleCounter()
    // =======================
    // Reset PMSICR_EL1().COUNT
    func SPEResetSampleCounter()
    begin
        PMSICR_EL1().COUNT[31:8] = PMSIRR_EL1().INTERVAL;
        if PMSIRR_EL1().RND == ‘1’ && !IsFeatureImplemented(FEAT_SPE_ERnd) then
            PMSICR_EL1().COUNT[7:0] = SPEGetRandomInterval();
        else
            PMSICR_EL1().COUNT[7:0] = Zeros{8};
        end;
    end;

</div>

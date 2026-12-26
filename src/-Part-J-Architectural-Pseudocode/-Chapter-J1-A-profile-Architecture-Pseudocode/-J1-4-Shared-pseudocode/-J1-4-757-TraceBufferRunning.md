##### ​J1.4.757 TraceBufferRunning

##### J1.4.757 TraceBufferRunning

<div>

    // TraceBufferRunning()
    // ====================
    func TraceBufferRunning() => boolean
    begin
        if !TraceBufferEnabled() then
            return FALSE;
        end;
        var stopped : boolean = TRBSR_EL1().S == ‘1’;
        if IsFeatureImplemented(FEAT_TRBE_EXC) && SelfHostedTraceEnabled() then
            if HaveEL(EL3) && MDCR_EL3().TRBEE == ‘1x’ then
                stopped = stopped || (TRBSR_EL3().S == ‘1’);
            end;
            if EffectiveTRFCR_EL2_EE() == ‘1x’ then
                stopped = stopped || (TRBSR_EL2().S == ‘1’);
            end;
        end;
        return !stopped;
    end;

</div>

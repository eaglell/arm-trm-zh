##### ​J1.4.740 DetectedTraceTrigger

##### J1.4.740 DetectedTraceTrigger

<div>

    // DetectedTraceTrigger()
    // ======================
    // Called when the trace unit detects a trace trigger
    func DetectedTraceTrigger()
    begin
        if TraceBufferRunning() then
            let target_el : bits(2) = DefaultTRBEEvent();
            if TRBSR_EL(target_el).TRG == ‘0’ then
                TRBSR_EL(target_el).TRG = ‘1’;
                if IsZero(TRBTRG_EL1().TRG) && TRBLIMITR_EL1().TM != ‘11’ then
                    TraceUnitFlush();
                    TraceUnitFlushOnTriggerComplete();
                end;
            end;
        end;
    end;

</div>

##### ​J1.4.758
TraceUnitFlushOnTriggerComplete

##### J1.4.758 TraceUnitFlushOnTriggerComplete

<div>

    // TraceUnitFlushOnTriggerComplete()
    // =================================
    // Called when a trace unit flush completes following a call to
    // TraceUnitFlush() due to a trace trigger.
    func TraceUnitFlushOnTriggerComplete()
    begin
        if TRBLIMITR_EL1().TM == ‘00’ then     // Stop on trigger
            let bsc : bits(6) = ‘000010’;      // Trigger event
            OtherTRBEManagementEvent(bsc);
        elsif TRBLIMITR_EL1().TM != ‘11’ then  // Not Ignore trigger
            let target_el : bits(2) = DefaultTRBEEvent();
            TRBSR_EL(target_el).IRQ = ‘1’;     // Assert interrupt or exception
        end;
    end;

</div>

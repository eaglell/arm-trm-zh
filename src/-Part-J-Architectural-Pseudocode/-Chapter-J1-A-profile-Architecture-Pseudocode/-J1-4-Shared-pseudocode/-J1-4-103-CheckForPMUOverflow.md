##### ​J1.4.103 CheckForPMUOverflow

##### J1.4.103 CheckForPMUOverflow

<div>

    // CheckForPMUOverflow()
    // =====================
    // Called before each instruction is executed.
    // If a PMU event counter has overflowed, this function might do any of:
    //  - Signal a Performance Monitors overflow interrupt request.
    //  - Signal a CTI Performance Monitors overflow event.
    //  - Generate an External Debug Request debug event.
    //  - Generate a BRBE freeze event.
    func CheckForPMUOverflow()
    begin
        let include_r1 : boolean = TRUE;
        let include_r2 : boolean = TRUE;
        let include_r3 : boolean = TRUE;
        let enabled : boolean = PMUInterruptEnabled();
        let pmuirq : boolean = CheckPMUOverflowCondition(PMUOverflowCondition_IRQ,
                                                         include_r1, include_r2, include_r3);
        SetInterruptRequestLevel(InterruptID_PMUIRQ,
                                 if enabled && pmuirq then HIGH else LOW);
        CTI_SetEventLevel(CrossTriggerIn_PMUOverflow,
                          if pmuirq then HIGH else LOW);
        if ShouldBRBEFreeze() then
            BRBEFreeze();
        end;
        return;
    end;

</div>

##### ​J1.2.41 AArch64_TRCIT

##### J1.2.41 AArch64_TRCIT

<div>

    // AArch64_TRCIT()
    // ===============
    // Determines whether an Instrumentation trace packet should
    // be generated and then generates an instrumentation trace packet
    // containing the value of the register passed as an argument
    func AArch64_TRCIT(Xt : bits(64))
    begin
        let ss : SecurityState = CurrentSecurityState();
        if TraceInstrumentationAllowed(ss, PSTATE.EL) then
            TraceInstrumentation(Xt);
        end;
    end;

</div>

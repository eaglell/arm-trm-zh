##### ​J1.4.772 TraceContextIDR2

##### J1.4.772 TraceContextIDR2

<div>

    // TraceContextIDR2()
    // ==================
    func TraceContextIDR2() => boolean
    begin
        if !TraceAllowed(PSTATE.EL)|| !HaveEL(EL2) then return FALSE; end;
        return (!SelfHostedTraceEnabled() || TRFCR_EL2().CX == ‘1’);
    end;

</div>

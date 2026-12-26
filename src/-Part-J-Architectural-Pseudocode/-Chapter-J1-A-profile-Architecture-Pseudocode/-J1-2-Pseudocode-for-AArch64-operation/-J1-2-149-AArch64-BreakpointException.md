##### ​J1.2.149
AArch64_BreakpointException

##### J1.2.149 AArch64_BreakpointException

<div>

    // AArch64_BreakpointException()
    // =============================
    noreturn func AArch64_BreakpointException(fault : FaultRecord)
    begin
        assert PSTATE.EL != EL3;
        let route_to_el2 : boolean = (PSTATE.EL IN {EL0, EL1} && EL2Enabled() &&
                                      (HCR_EL2().TGE == ‘1’ || MDCR_EL2().TDE == ‘1’));
        let preferred_exception_return : bits(64) = ThisInstrAddr{64}();
        var target_el : bits(2);
        let vect_offset : integer = 0x0;
        target_el = if (PSTATE.EL == EL2 || route_to_el2) then EL2 else EL1;
        let vaddress : bits(64)      = ARBITRARY : bits(64);
        let except : ExceptionRecord = AArch64_AbortSyndrome(Exception_Breakpoint, fault, target_el);
        AArch64_TakeException(target_el, except, preferred_exception_return, vect_offset);
    end;

</div>

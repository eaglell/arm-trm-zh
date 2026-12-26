##### ​J1.2.136
AArch64_RaiseTagCheckFault

##### J1.2.136 AArch64_RaiseTagCheckFault

<div>

    // AArch64_RaiseTagCheckFault()
    // ============================
    // Raise a Tag Check Fault exception.
    noreturn func AArch64_RaiseTagCheckFault(fault : FaultRecord)
    begin
        let preferred_exception_return : bits(64) = ThisInstrAddr{64}();
        let vect_offset : integer = 0x0;
        var target_el : bits(2) = EL1;
        if UInt(PSTATE.EL) > UInt(EL1) then
            target_el = PSTATE.EL;
        elsif PSTATE.EL == EL0 && EL2Enabled() && HCR_EL2().TGE == ‘1’ then
            target_el = EL2;
        end;
        let except : ExceptionRecord = AArch64_AbortSyndrome(Exception_DataAbort, fault, target_el);
        AArch64_TakeException(target_el, except, preferred_exception_return, vect_offset);
    end;

</div>

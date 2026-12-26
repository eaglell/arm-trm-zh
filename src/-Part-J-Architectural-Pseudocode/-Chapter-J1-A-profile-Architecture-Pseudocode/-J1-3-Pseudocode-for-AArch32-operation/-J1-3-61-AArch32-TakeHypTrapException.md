##### ​J1.3.61
AArch32_TakeHypTrapException

##### J1.3.61 AArch32_TakeHypTrapException

<div>

    // AArch32_TakeHypTrapException()
    // ==============================
    // Exceptions routed to Hyp mode as a Hyp Trap exception.
    noreturn func AArch32_TakeHypTrapException(ec : integer)
    begin
        let except : ExceptionRecord = AArch32_SystemAccessTrapSyndrome(ThisInstr(), ec);
        AArch32_TakeHypTrapException(except);
    end;
    // AArch32_TakeHypTrapException()
    // ==============================
    // Exceptions routed to Hyp mode as a Hyp Trap exception.
    noreturn func AArch32_TakeHypTrapException(except : ExceptionRecord)
    begin
        assert HaveEL(EL2) && CurrentSecurityState() == SS_NonSecure && ELUsingAArch32(EL2);
        let preferred_exception_return : bits(32) = ThisInstrAddr{32}();
        let vect_offset : integer = 0x14;
        AArch32_EnterHypMode(except, preferred_exception_return, vect_offset);
    end;

</div>

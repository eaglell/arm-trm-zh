##### ​J1.2.178 AArch64_SystemAccessTrap

##### J1.2.178 AArch64_SystemAccessTrap

<div>

    // AArch64_SystemAccessTrap()
    // ==========================
    // Trapped access to AArch64 System register or system instruction.
    noreturn func AArch64_SystemAccessTrap(target_el : bits(2), ec : integer)
    begin
        assert HaveEL(target_el) && target_el != EL0 && UInt(target_el) >= UInt(PSTATE.EL);
        let preferred_exception_return : bits(64) = ThisInstrAddr{64}();
        let vect_offset : integer = 0x0;
        let except : ExceptionRecord = AArch64_SystemAccessTrapSyndrome(ThisInstr(), ec);
        AArch64_TakeException(target_el, except, preferred_exception_return, vect_offset);
    end;

</div>

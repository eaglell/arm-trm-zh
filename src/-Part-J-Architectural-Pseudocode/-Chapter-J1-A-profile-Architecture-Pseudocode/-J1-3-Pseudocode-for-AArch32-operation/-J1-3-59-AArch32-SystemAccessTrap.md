##### ​J1.3.59 AArch32_SystemAccessTrap

##### J1.3.59 AArch32_SystemAccessTrap

<div>

    // AArch32_SystemAccessTrap()
    // ==========================
    // Trapped AArch32 System register access.
    noreturn func AArch32_SystemAccessTrap(mode : bits(5), ec : integer)
    begin
        let (valid, target_el) : (boolean, bits(2)) = ELFromM32(mode);
        assert valid && HaveEL(target_el) && target_el != EL0 && UInt(target_el) >= UInt(PSTATE.EL);
        if target_el == EL2 then
            let except : ExceptionRecord = AArch32_SystemAccessTrapSyndrome(ThisInstr(), ec);
            AArch32_TakeHypTrapException(except);
        else
            AArch32_TakeUndefInstrException();
        end;
    end;

</div>

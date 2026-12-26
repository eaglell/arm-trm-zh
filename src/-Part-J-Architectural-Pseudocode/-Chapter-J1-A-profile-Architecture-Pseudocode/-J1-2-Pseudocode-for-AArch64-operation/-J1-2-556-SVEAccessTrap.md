##### ​J1.2.556 SVEAccessTrap

##### J1.2.556 SVEAccessTrap

<div>

    // SVEAccessTrap()
    // ===============
    // Trapped access to SVE registers due to CPACR_EL1, CPTR_EL2, or CPTR_EL3.
    noreturn func SVEAccessTrap(target_el : bits(2))
    begin
        assert UInt(target_el) >= UInt(PSTATE.EL) && target_el != EL0 && HaveEL(target_el);
        let route_to_el2 : boolean = target_el == EL1 && EL2Enabled() && HCR_EL2().TGE == ‘1’;
        let except : ExceptionRecord              = ExceptionSyndrome(Exception_SVEAccessTrap);
        let preferred_exception_return : bits(64) = ThisInstrAddr{64}();
        let vect_offset : integer{}               = 0x0;
        if route_to_el2 then
            AArch64_TakeException(EL2, except, preferred_exception_return, vect_offset);
        else
            AArch64_TakeException(target_el, except, preferred_exception_return, vect_offset);
        end;
    end;

</div>

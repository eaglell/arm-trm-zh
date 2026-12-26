##### ​J1.2.418 TrapPACUse

##### J1.2.418 TrapPACUse

<div>

    // TrapPACUse()
    // ============
    // Used for the trapping of the pointer authentication functions by higher exception
    // levels.
    noreturn func TrapPACUse(target_el : bits(2))
    begin
        assert HaveEL(target_el) && target_el !=  EL0 && UInt(target_el) >= UInt(PSTATE.EL);
        let preferred_exception_return : bits(64) = ThisInstrAddr{64}();
        var except : ExceptionRecord;
        let vect_offset : integer = 0;
        except = ExceptionSyndrome(Exception_PACTrap);
        AArch64_TakeException(target_el, except, preferred_exception_return, vect_offset);
    end;

</div>

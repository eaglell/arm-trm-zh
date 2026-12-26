##### ​J1.2.177 AArch64_OtherInstrTrap

##### J1.2.177 AArch64_OtherInstrTrap

<div>

    // AArch64_OtherInstrTrap()
    // ========================
    // Trapped access to the following instructions:
    // - LD64B
    // - ST64B
    // - ST64BV
    // - ST64BV0
    // - PSB
    // - TSB
    noreturn func AArch64_OtherInstrTrap(target_el : bits(2), iss : bits(25))
    begin
        let preferred_exception_return : bits(64) = ThisInstrAddr{64}();
        let vect_offset : integer = 0x0;
        var except : ExceptionRecord = ExceptionSyndrome(Exception_OtherTrap);
        except.syndrome.iss = iss;
        AArch64_TakeException(target_el, except, preferred_exception_return, vect_offset);
    end;

</div>

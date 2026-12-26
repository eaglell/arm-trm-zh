##### ​J1.2.381 AArch64_PACFailException

##### J1.2.381 AArch64_PACFailException

<div>

    // AArch64_PACFailException()
    // ==========================
    // Generates a PAC Fail Exception
    noreturn func AArch64_PACFailException(syndrome : bits(2))
    begin
        let route_to_el2 : boolean = PSTATE.EL == EL0 && EL2Enabled() && HCR_EL2().TGE == ‘1’;
        let preferred_exception_return : bits(64) = ThisInstrAddr{64}();
        let vect_offset : integer = 0x0;
        var except : ExceptionRecord = ExceptionSyndrome(Exception_PACFail);
        except.syndrome.iss[1:0]     = syndrome;
        except.syndrome.iss[24:2]    = Zeros{23};                // RES0
        if UInt(PSTATE.EL) > UInt(EL0) then
            AArch64_TakeException(PSTATE.EL, except, preferred_exception_return, vect_offset);
        elsif route_to_el2 then
            AArch64_TakeException(EL2, except, preferred_exception_return, vect_offset);
        else
            AArch64_TakeException(EL1, except, preferred_exception_return, vect_offset);
        end;
    end;

</div>

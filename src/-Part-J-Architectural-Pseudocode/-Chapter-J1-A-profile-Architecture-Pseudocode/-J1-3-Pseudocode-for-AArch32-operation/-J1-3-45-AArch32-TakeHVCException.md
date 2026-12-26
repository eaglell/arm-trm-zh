##### ​J1.3.45 AArch32_TakeHVCException

##### J1.3.45 AArch32_TakeHVCException

<div>

    // AArch32_TakeHVCException()
    // ==========================
    noreturn func AArch32_TakeHVCException(immediate : bits(16))
    begin
        assert HaveEL(EL2) && ELUsingAArch32(EL2);
        AArch32_ITAdvance();
        SSAdvance();
        let preferred_exception_return : bits(32) = NextInstrAddr{32}();
        let vect_offset : integer{} = 0x08;
        var except : ExceptionRecord = ExceptionSyndrome(Exception_HypervisorCall);
        except.syndrome.iss[15:0] = immediate;
        if PSTATE.EL == EL2 then
            AArch32_EnterHypMode(except, preferred_exception_return, vect_offset);
        else
            AArch32_EnterHypMode(except, preferred_exception_return, 0x14);
        end;
    end;

</div>

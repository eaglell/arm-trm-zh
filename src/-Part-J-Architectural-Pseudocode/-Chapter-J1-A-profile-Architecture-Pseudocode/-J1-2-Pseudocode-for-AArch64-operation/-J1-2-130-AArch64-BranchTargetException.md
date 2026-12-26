##### ​J1.2.130
AArch64_BranchTargetException

##### J1.2.130 AArch64_BranchTargetException

<div>

    // AArch64_BranchTargetException()
    // ===============================
    // Generate branch target exception.
    noreturn func AArch64_BranchTargetException(vaddress : bits(52))
    begin
        let preferred_exception_return : bits(64) = ThisInstrAddr{64}();
        let vect_offset : integer = 0x0;
        var except : ExceptionRecord = ExceptionSyndrome(Exception_BranchTarget);
        except.syndrome.iss[1:0]   = PSTATE.BTYPE;
        except.syndrome.iss[24:2]  = Zeros{23};         // RES0
        var target_el : bits(2) = EL1;
        if UInt(PSTATE.EL) > UInt(EL1) then
            target_el = PSTATE.EL;
        elsif PSTATE.EL == EL0 && EL2Enabled() && HCR_EL2().TGE == ‘1’ then
            target_el = EL2;
        end;
        AArch64_TakeException(target_el, except, preferred_exception_return, vect_offset);
    end;

</div>

##### ​J1.3.63
AArch32_TakeUndefInstrException

##### J1.3.63 AArch32_TakeUndefInstrException

<div>

    // AArch32_TakeUndefInstrException()
    // =================================
    noreturn func AArch32_TakeUndefInstrException(except : ExceptionRecord)
    begin
        let route_to_hyp : boolean = PSTATE.EL == EL0 && EL2Enabled() && HCR().TGE == ‘1’;
        let preferred_exception_return : bits(32) = ThisInstrAddr{32}();
        let vect_offset : integer = 0x04;
        let lr_offset : integer = if CurrentInstrSet() == InstrSet_A32 then 4 else 2;
        if PSTATE.EL == EL2 then
            AArch32_EnterHypMode(except, preferred_exception_return, vect_offset);
        elsif route_to_hyp then
            AArch32_EnterHypMode(except, preferred_exception_return, 0x14);
        else
            AArch32_EnterMode(M32_Undef, preferred_exception_return, lr_offset, vect_offset);
        end;
    end;
    // AArch32_TakeUndefInstrException()
    // =================================
    noreturn func AArch32_TakeUndefInstrException()
    begin
        let except : ExceptionRecord = ExceptionSyndrome(Exception_Uncategorized);
        AArch32_TakeUndefInstrException(except);
    end;

</div>

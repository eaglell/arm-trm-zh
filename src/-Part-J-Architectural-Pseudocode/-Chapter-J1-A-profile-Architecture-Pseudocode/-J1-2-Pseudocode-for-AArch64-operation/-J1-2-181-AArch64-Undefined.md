##### ​J1.2.181 AArch64_Undefined

##### J1.2.181 AArch64_Undefined

<div>

    // AArch64_Undefined()
    // ===================
    noreturn func AArch64_Undefined()
    begin
        let route_to_el2 : boolean = PSTATE.EL == EL0 && EL2Enabled() && HCR_EL2().TGE == ‘1’;
        let preferred_exception_return : bits(64) = ThisInstrAddr{64}();
        let vect_offset : integer = 0x0;
        let except : ExceptionRecord = ExceptionSyndrome(Exception_Uncategorized);
        if UInt(PSTATE.EL) > UInt(EL1) then
            AArch64_TakeException(PSTATE.EL, except, preferred_exception_return, vect_offset);
        elsif route_to_el2 then
            AArch64_TakeException(EL2, except, preferred_exception_return, vect_offset);
        else
            AArch64_TakeException(EL1, except, preferred_exception_return, vect_offset);
        end;
    end;

</div>

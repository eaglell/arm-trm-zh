##### ​J1.2.175 AArch64_CheckIllegalState

##### J1.2.175 AArch64_CheckIllegalState

<div>

    // AArch64_CheckIllegalState()
    // ===========================
    // Check PSTATE.IL bit and generate Illegal Execution state exception if set.
    func AArch64_CheckIllegalState()
    begin
        if PSTATE.IL == ‘1’ then
            let route_to_el2 : boolean = PSTATE.EL == EL0 && EL2Enabled() && HCR_EL2().TGE == ‘1’;
            let preferred_exception_return : bits(64) = ThisInstrAddr{64}();
            let vect_offset : integer = 0x0;
            let except : ExceptionRecord = ExceptionSyndrome(Exception_IllegalState);
            if UInt(PSTATE.EL) > UInt(EL1) then
                AArch64_TakeException(PSTATE.EL, except, preferred_exception_return, vect_offset);
            elsif route_to_el2 then
                AArch64_TakeException(EL2, except, preferred_exception_return, vect_offset);
            else
                AArch64_TakeException(EL1, except, preferred_exception_return, vect_offset);
            end;
        end;
    end;

</div>

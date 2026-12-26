##### ​J1.3.57 AArch32_CheckIllegalState

##### J1.3.57 AArch32_CheckIllegalState

<div>

    // AArch32_CheckIllegalState()
    // ===========================
    // Check PSTATE.IL bit and generate Illegal Execution state exception if set.
    func AArch32_CheckIllegalState()
    begin
        if AArch32_GeneralExceptionsToAArch64() then
            AArch64_CheckIllegalState();
        elsif PSTATE.IL == ‘1’ then
            let route_to_hyp : boolean = PSTATE.EL == EL0 && EL2Enabled() && HCR().TGE == ‘1’;
            let preferred_exception_return : bits(32) = ThisInstrAddr{32}();
            let vect_offset : integer = 0x04;
            if PSTATE.EL == EL2 || route_to_hyp then
                let except : ExceptionRecord = ExceptionSyndrome(Exception_IllegalState);
                if PSTATE.EL == EL2 then
                    AArch32_EnterHypMode(except, preferred_exception_return, vect_offset);
                else
                    AArch32_EnterHypMode(except, preferred_exception_return, 0x14);
                end;
            else
                AArch32_TakeUndefInstrException();
            end;
        end;
    end;

</div>

##### ​J1.3.47 AArch32_TakeSVCException

##### J1.3.47 AArch32_TakeSVCException

<div>

    // AArch32_TakeSVCException()
    // ==========================
    noreturn func AArch32_TakeSVCException(immediate : bits(16))
    begin
        AArch32_ITAdvance();
        SSAdvance();
        let route_to_hyp : boolean = PSTATE.EL == EL0 && EL2Enabled() && HCR().TGE == ‘1’;
        let preferred_exception_return : bits(32) = NextInstrAddr{32}();
        let vect_offset : integer{} = 0x08;
        let lr_offset : integer{} = 0;
        if PSTATE.EL == EL2 || route_to_hyp then
            var except : ExceptionRecord = ExceptionSyndrome(Exception_SupervisorCall);
            except.syndrome.iss[15:0] = immediate;
            if PSTATE.EL == EL2 then
                AArch32_EnterHypMode(except, preferred_exception_return, vect_offset);
            else
                AArch32_EnterHypMode(except, preferred_exception_return, 0x14);
            end;
        else
            AArch32_EnterMode(M32_Svc, preferred_exception_return, lr_offset, vect_offset);
        end;
    end;

</div>

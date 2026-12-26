##### ​J1.2.161 AArch64_CallSupervisor

##### J1.2.161 AArch64_CallSupervisor

<div>

    // AArch64_CallSupervisor()
    // ========================
    // Calls the Supervisor
    noreturn func AArch64_CallSupervisor(immediate : bits(16))
    begin
        if UsingAArch32() then AArch32_ITAdvance(); end;
        SSAdvance();
        let route_to_el2 : boolean = PSTATE.EL == EL0 && EL2Enabled() && HCR_EL2().TGE == ‘1’;
        let preferred_exception_return : bits(64) = NextInstrAddr{64}();
        let vect_offset : integer{} = 0x0;
        var except : ExceptionRecord = ExceptionSyndrome(Exception_SupervisorCall);
        except.syndrome.iss[15:0] = immediate;
        if IsFeatureImplemented(FEAT_PAuth_LR) then PSTATE.PACM = ‘0’; end;
        if UInt(PSTATE.EL) > UInt(EL1) then
            AArch64_TakeException(PSTATE.EL, except, preferred_exception_return, vect_offset);
        elsif route_to_el2 then
            AArch64_TakeException(EL2, except, preferred_exception_return, vect_offset);
        else
            AArch64_TakeException(EL1, except, preferred_exception_return, vect_offset);
        end;
    end;

</div>

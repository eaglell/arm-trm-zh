##### ​J1.2.159 AArch64_CallHypervisor

##### J1.2.159 AArch64_CallHypervisor

<div>

    // AArch64_CallHypervisor()
    // ========================
    // Performs a HVC call
    noreturn func AArch64_CallHypervisor(immediate : bits(16))
    begin
        assert HaveEL(EL2);
        if UsingAArch32() then AArch32_ITAdvance(); end;
        SSAdvance();
        let preferred_exception_return : bits(64) = NextInstrAddr{64}();
        let vect_offset : integer{} = 0x0;
        var except : ExceptionRecord = ExceptionSyndrome(Exception_HypervisorCall);
        except.syndrome.iss[15:0] = immediate;
        if IsFeatureImplemented(FEAT_PAuth_LR) then PSTATE.PACM = ‘0’; end;
        if PSTATE.EL == EL3 then
            AArch64_TakeException(EL3, except, preferred_exception_return, vect_offset);
        else
            AArch64_TakeException(EL2, except, preferred_exception_return, vect_offset);
        end;
    end;

</div>

##### ​J1.2.160 AArch64_CallSecureMonitor

##### J1.2.160 AArch64_CallSecureMonitor

<div>

    // AArch64_CallSecureMonitor()
    // ===========================
    noreturn func AArch64_CallSecureMonitor(immediate : bits(16))
    begin
        assert HaveEL(EL3) && !ELUsingAArch32(EL3);
        if UsingAArch32() then AArch32_ITAdvance(); end;
        HSAdvance();
        SSAdvance();
        let preferred_exception_return : bits(64) = NextInstrAddr{64}();
        let vect_offset : integer{} = 0x0;
        var except : ExceptionRecord = ExceptionSyndrome(Exception_MonitorCall);
        except.syndrome.iss[15:0] = immediate;
        if IsFeatureImplemented(FEAT_PAuth_LR) then PSTATE.PACM = ‘0’; end;
        AArch64_TakeException(EL3, except, preferred_exception_return, vect_offset);
    end;

</div>

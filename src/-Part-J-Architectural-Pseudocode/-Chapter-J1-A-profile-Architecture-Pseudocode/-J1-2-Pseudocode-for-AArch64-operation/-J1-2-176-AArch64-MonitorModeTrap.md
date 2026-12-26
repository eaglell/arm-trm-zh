##### ​J1.2.176 AArch64_MonitorModeTrap

##### J1.2.176 AArch64_MonitorModeTrap

<div>

    // AArch64_MonitorModeTrap()
    // =========================
    // Trapped use of Monitor mode features in a Secure EL1 AArch32 mode
    noreturn func AArch64_MonitorModeTrap()
    begin
        let preferred_exception_return : bits(64) = ThisInstrAddr{64}();
        let vect_offset : integer                 = 0x0;
        let except : ExceptionRecord              = ExceptionSyndrome(Exception_Uncategorized);
        if IsSecureEL2Enabled() then
            AArch64_TakeException(EL2, except, preferred_exception_return, vect_offset);
        end;
        AArch64_TakeException(EL3, except, preferred_exception_return, vect_offset);
    end;

</div>

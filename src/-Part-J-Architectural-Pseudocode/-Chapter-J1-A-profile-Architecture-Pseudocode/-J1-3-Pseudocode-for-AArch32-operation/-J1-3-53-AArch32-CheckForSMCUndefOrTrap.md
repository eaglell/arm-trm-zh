##### ​J1.3.53
AArch32_CheckForSMCUndefOrTrap

##### J1.3.53 AArch32_CheckForSMCUndefOrTrap

<div>

    // AArch32_CheckForSMCUndefOrTrap()
    // ================================
    // Check for UNDEFINED or trap on SMC instruction
    func AArch32_CheckForSMCUndefOrTrap()
    begin
        if !HaveEL(EL3) || PSTATE.EL == EL0 then
            Undefined();
        end;
        if EL2Enabled() && !ELUsingAArch32(EL2) then
            AArch64_CheckForSMCUndefOrTrap(Zeros{16});
        else
            let route_to_hyp : boolean = EL2Enabled() && PSTATE.EL == EL1 && HCR().TSC == ‘1’;
            if route_to_hyp then
                let except : ExceptionRecord = ExceptionSyndrome(Exception_MonitorCall);
                AArch32_TakeHypTrapException(except);
            end;
        end;
    end;

</div>

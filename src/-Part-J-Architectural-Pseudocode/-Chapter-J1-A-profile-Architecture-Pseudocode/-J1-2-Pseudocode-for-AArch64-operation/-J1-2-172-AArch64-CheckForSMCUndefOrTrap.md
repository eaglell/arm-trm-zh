##### ​J1.2.172
AArch64_CheckForSMCUndefOrTrap

##### J1.2.172 AArch64_CheckForSMCUndefOrTrap

<div>

    // AArch64_CheckForSMCUndefOrTrap()
    // ================================
    // Check for UNDEFINED or trap on SMC instruction
    func AArch64_CheckForSMCUndefOrTrap(imm : bits(16))
    begin
        if PSTATE.EL == EL0 then Undefined(); end;
        if (!(PSTATE.EL == EL1 && EL2Enabled() && HCR_EL2().TSC == ‘1’) &&
            HaveEL(EL3) && SCR_EL3().SMD == ‘1’) then
            Undefined();
        end;
        var route_to_el2 : boolean = FALSE;
        if !HaveEL(EL3) then
            if (PSTATE.EL == EL1 && EL2Enabled() && HCR_EL2().TSC == ‘1’ &&
                  (EffectiveHCR_EL2_NVx() == ‘xx1’ ||
                  (ImpDefBool(“Trap SMC execution at EL1 to EL2”)))) then
                route_to_el2 = TRUE;
            else
                Undefined();
            end;
        else
            route_to_el2 = PSTATE.EL == EL1 && EL2Enabled() && HCR_EL2().TSC == ‘1’;
        end;
        if route_to_el2 then
            let preferred_exception_return : bits(64) = ThisInstrAddr{64}();
            let vect_offset : integer = 0x0;
            var except : ExceptionRecord = ExceptionSyndrome(Exception_MonitorCall);
            except.syndrome.iss[15:0] = imm;
            except.trappedsyscallinst = TRUE;
            AArch64_TakeException(EL2, except, preferred_exception_return, vect_offset);
        end;
    end;

</div>

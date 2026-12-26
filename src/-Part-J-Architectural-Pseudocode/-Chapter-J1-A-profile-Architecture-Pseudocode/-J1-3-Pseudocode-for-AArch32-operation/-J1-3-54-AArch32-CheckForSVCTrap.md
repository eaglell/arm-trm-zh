##### ​J1.3.54 AArch32_CheckForSVCTrap

##### J1.3.54 AArch32_CheckForSVCTrap

<div>

    // AArch32_CheckForSVCTrap()
    // =========================
    // Check for trap on SVC instruction
    func AArch32_CheckForSVCTrap(immediate : bits(16))
    begin
        if IsFeatureImplemented(FEAT_FGT) then
            let route_to_el2 : boolean = (PSTATE.EL == EL0 && !ELUsingAArch32(EL1) && EL2Enabled() &&
                                          HFGITR_EL2().SVC_EL0 == ‘1’ &&
                                          (!IsInHost() && (!HaveEL(EL3) || SCR_EL3().FGTEn == ‘1’)));
            if route_to_el2 then
                var except : ExceptionRecord = ExceptionSyndrome(Exception_SupervisorCall);
                except.syndrome.iss[15:0] = immediate;
                except.trappedsyscallinst = TRUE;
                let preferred_exception_return : bits(64) = ThisInstrAddr{64}();
                let vect_offset : integer = 0x0;
                AArch64_TakeException(EL2, except, preferred_exception_return, vect_offset);
            end;
        end;
    end;

</div>

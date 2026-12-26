##### ​J1.2.171 AArch64_CheckForERetTrap

##### J1.2.171 AArch64_CheckForERetTrap

<div>

    // AArch64_CheckForERetTrap()
    // ==========================
    // Check for trap on ERET, ERETAA, ERETAB instruction
    func AArch64_CheckForERetTrap(eret_with_pac : boolean, pac_uses_key_a : boolean)
    begin
        if PSTATE.EL == EL1 && EL2Enabled() then
            var route_to_el2 : boolean = FALSE;
            // Check for a fine-grained trap by the hypervisor.
            if (IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == ‘1’) &&
                  HFGITR_EL2().ERET == ‘1’) then
                route_to_el2 = TRUE;
            // Check for a trap by the Effective value of the HCR_EL2.NV bit
            elsif EffectiveHCR_EL2_NVx()[0] == ‘1’ then
                // Check for a trap by NVHCR_EL2.TGE based on the SPSR_EL1().M[3:2] value
                if EffectiveHCRX_EL2_NVTGE() == ‘1’ then
                    route_to_el2 = NVHCR_EL2().TGE == ‘0’ && SPSR_EL1()[3:2] == ‘0x’;
                else
                    route_to_el2 = TRUE;
                end;
            end;
            if route_to_el2 then
                let preferred_exception_return : bits(64) = ThisInstrAddr{64}();
                let vect_offset : integer = 0x0;
                var except : ExceptionRecord = ExceptionSyndrome(Exception_ERetTrap);
                if !eret_with_pac then                             // ERET
                    except.syndrome.iss[1] = ‘0’;
                    except.syndrome.iss[0] = ‘0’;                  // RES0
                else
                    except.syndrome.iss[1] = ‘1’;
                    except.syndrome.iss[0] = if pac_uses_key_a then ‘0’ else ‘1’;
                end;
                AArch64_TakeException(EL2, except, preferred_exception_return, vect_offset);
            end;
        end;
        return;
    end;

</div>

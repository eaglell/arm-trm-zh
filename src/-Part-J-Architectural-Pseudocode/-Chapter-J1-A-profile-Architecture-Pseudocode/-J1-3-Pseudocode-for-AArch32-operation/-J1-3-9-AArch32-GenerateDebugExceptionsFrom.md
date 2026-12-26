##### ​J1.3.9
AArch32_GenerateDebugExceptionsFrom

##### J1.3.9 AArch32_GenerateDebugExceptionsFrom

<div>

    // AArch32_GenerateDebugExceptionsFrom()
    // =====================================
    func AArch32_GenerateDebugExceptionsFrom(from_el : bits(2), from_state : SecurityState) => boolean
    begin
        if !ELUsingAArch32(DebugTargetFrom(from_state)) then
            let mask : bit = ‘0’;    // No PSTATE.D in AArch32 state
            return AArch64_GenerateDebugExceptionsFrom(from_el, from_state, mask);
        end;
        if DBGOSLSR().OSLK == ‘1’ || DoubleLockStatus() || Halted() then
            return FALSE;
        end;
        var enabled : boolean;
        if HaveEL(EL3) && from_state == SS_Secure then
            assert from_el != EL2;    // Secure EL2 always uses AArch64
            if IsSecureEL2Enabled() then
                // Implies that EL3 and EL2 both using AArch64
                enabled = MDCR_EL3().SDD == ‘0’;
            else
                let spd : bits(2) = if ELUsingAArch32(EL3) then SDCR().SPD else MDCR_EL3().SPD32;
                if spd[1] == ‘1’ then
                    enabled = spd[0] == ‘1’;
                else
                    // SPD == 0b01 is reserved, but behaves the same as 0b00.
                    enabled = AArch32_SelfHostedSecurePrivilegedInvasiveDebugEnabled();
                end;
            end;
            if from_el == EL0 then enabled = enabled || SDER().SUIDEN == ‘1’; end;
        else
            enabled = from_el != EL2;
        end;
        return enabled;
    end;

</div>

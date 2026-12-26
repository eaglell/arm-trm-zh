##### ​J1.2.170 AArch64_CheckFPEnabled

##### J1.2.170 AArch64_CheckFPEnabled

<div>

    // AArch64_CheckFPEnabled()
    // ========================
    // Check against CPACR
    func AArch64_CheckFPEnabled()
    begin
        if PSTATE.EL IN {EL0, EL1} && !IsInHost() then
            // Check if access disabled in CPACR_EL1
            var disabled : boolean;
            case CPACR_EL1().FPEN of
                when ‘x0’ => disabled = TRUE;
                when ‘01’ => disabled = PSTATE.EL == EL0;
                when ‘11’ => disabled = FALSE;
            end;
            if disabled then AArch64_AdvSIMDFPAccessTrap(EL1); end;
        end;
        AArch64_CheckFPAdvSIMDTrap();               // Also check against CPTR_EL2 and CPTR_EL3
    end;

</div>

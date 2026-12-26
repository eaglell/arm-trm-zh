##### ​J1.2.183 CheckLDST64BEnabled

##### J1.2.183 CheckLDST64BEnabled

<div>

    // CheckLDST64BEnabled()
    // =====================
    // Checks for trap on ST64B and LD64B instructions
    func CheckLDST64BEnabled(acqrel : boolean)
    begin
        var trap : boolean = FALSE;
        let iss : bits(25) = 0x2[24:0];
        var target_el : bits(2);
        if PSTATE.EL == EL0 then
            if !IsInHost() then
                trap = SCTLR_EL1().EnALS == ‘0’;
                target_el = if EL2Enabled() && HCR_EL2().TGE == ‘1’ then EL2 else EL1;
            else
                trap = SCTLR_EL2().EnALS == ‘0’;
                target_el = EL2;
            end;
        else
            target_el = EL1;
        end;
        if !trap && EL2Enabled() && ((PSTATE.EL == EL0 && !IsInHost()) || PSTATE.EL == EL1) then
            trap = !IsHCRXEL2Enabled() || HCRX_EL2().EnALS == ‘0’;
            target_el = EL2;
        end;
        if trap then AArch64_OtherInstrTrap(target_el, iss); end;
    end;

</div>

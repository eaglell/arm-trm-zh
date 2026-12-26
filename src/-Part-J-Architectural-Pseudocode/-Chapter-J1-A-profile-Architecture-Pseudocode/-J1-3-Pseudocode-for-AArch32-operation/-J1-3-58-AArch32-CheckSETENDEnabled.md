##### ​J1.3.58 AArch32_CheckSETENDEnabled

##### J1.3.58 AArch32_CheckSETENDEnabled

<div>

    // AArch32_CheckSETENDEnabled()
    // ============================
    // Check whether the AArch32 SETEND instruction is disabled.
    func AArch32_CheckSETENDEnabled()
    begin
        var setend_disabled : bit;
        if PSTATE.EL == EL2 then
            setend_disabled = HSCTLR().SED;
        else
            setend_disabled = (if ELUsingAArch32(EL1) then SCTLR().SED else SCTLR_ELx().SED);
        end;
        if setend_disabled == ‘1’ then
            Undefined();
        end;
        return;
    end;

</div>

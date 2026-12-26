##### ​J1.3.155 AArch32_WriteModeByInstr

##### J1.3.155 AArch32_WriteModeByInstr

<div>

    // AArch32_WriteModeByInstr()
    // ==========================
    // Function for dealing with writes to PSTATE.M from an AArch32 instruction, and ensuring that
    // illegal state changes are correctly flagged in PSTATE.IL.
    func AArch32_WriteModeByInstr(mode : bits(5))
    begin
        var (valid, el) : (boolean, bits(2)) = ELFromM32(mode);
        // ‘valid’ is set to FALSE if’ mode’ is invalid for this implementation or the current value
        // of SCR.NS/SCR_EL3.NS. Additionally, it is illegal for an instruction to write ‘mode’ to
        // PSTATE.EL if it would result in any of:
        // * A change to a mode that would cause entry to a higher Exception level.
        if UInt(el) > UInt(PSTATE.EL) then
            valid = FALSE;
        end;
        // * A change to or from Hyp mode.
        if (PSTATE.M == M32_Hyp || mode == M32_Hyp) && PSTATE.M != mode then
            valid = FALSE;
        end;
        // * When EL2 is implemented, the value of HCR.TGE is ‘1’, a change to a Non-secure EL1 mode.
        if (PSTATE.M == M32_Monitor && HaveEL(EL2) && el == EL1 && SCR().NS == ‘1’
                && HCR().TGE == ‘1’) then
            valid = FALSE;
        end;
        if !valid then
            PSTATE.IL = ‘1’;
        else
            AArch32_WriteMode(mode);
        end;
    end;

</div>

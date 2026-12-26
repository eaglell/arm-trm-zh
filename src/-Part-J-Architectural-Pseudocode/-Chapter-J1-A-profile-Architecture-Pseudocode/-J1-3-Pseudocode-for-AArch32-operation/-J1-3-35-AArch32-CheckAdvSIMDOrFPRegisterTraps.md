##### ​J1.3.35
AArch32_CheckAdvSIMDOrFPRegisterTraps

##### J1.3.35 AArch32_CheckAdvSIMDOrFPRegisterTraps

<div>

    // AArch32_CheckAdvSIMDOrFPRegisterTraps()
    // =======================================
    // Check if an instruction that accesses an Advanced SIMD and
    // floating-point System register is trapped by an appropriate HCR.TIDx
    // ID group trap control.
    func AArch32_CheckAdvSIMDOrFPRegisterTraps(reg : bits(4))
    begin
        if PSTATE.EL == EL1 && EL2Enabled() then
            let tid0 : bit = if ELUsingAArch32(EL2) then HCR().TID0 else HCR_EL2().TID0;
            let tid3 : bit = if ELUsingAArch32(EL2) then HCR().TID3 else HCR_EL2().TID3;
            if ((tid0 == ‘1’ && reg == ‘0000’) ||                            // FPSID
                  (tid3 == ‘1’ && reg IN {‘0101’, ‘0110’, ‘0111’})) then     // MVFRx
                if ELUsingAArch32(EL2) then
                    AArch32_SystemAccessTrap(M32_Hyp, 0x8);
                else
                    AArch64_AArch32SystemAccessTrap(EL2, 0x8);
                end;
            end;
        end;
    end;

</div>

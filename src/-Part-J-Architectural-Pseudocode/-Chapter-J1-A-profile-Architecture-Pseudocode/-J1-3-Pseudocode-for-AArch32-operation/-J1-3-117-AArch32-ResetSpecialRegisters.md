##### ​J1.3.117
AArch32_ResetSpecialRegisters

##### J1.3.117 AArch32_ResetSpecialRegisters

<div>

    // AArch32_ResetSpecialRegisters()
    // ===============================
    func AArch32_ResetSpecialRegisters()
    begin
        // AArch32 special registers
        SPSR_fiq()[31:0] = ARBITRARY : bits(32);
        SPSR_irq()[31:0] = ARBITRARY : bits(32);
        SPSR_svc()[31:0] = ARBITRARY : bits(32);
        SPSR_abt()[31:0] = ARBITRARY : bits(32);
        SPSR_und()[31:0] = ARBITRARY : bits(32);
        if HaveEL(EL2) then
            SPSR_hyp() = ARBITRARY : bits(32);
            ELR_hyp()  = ARBITRARY : bits(32);
        end;
        if HaveEL(EL3) then
            SPSR_mon() = ARBITRARY : bits(32);
        end;
        // External debug special registers
        DLR()   = ARBITRARY : bits(32);
        DSPSR() = ARBITRARY : bits(32);
        return;
    end;

</div>

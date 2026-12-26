##### ​J1.2.455
AArch64_ResetSpecialRegisters

##### J1.2.455 AArch64_ResetSpecialRegisters

<div>

    // AArch64_ResetSpecialRegisters()
    // ===============================
    func AArch64_ResetSpecialRegisters()
    begin
        // AArch64 special registers
        SP_EL0()       = ARBITRARY : bits(64);
        SP_EL1()       = ARBITRARY : bits(64);
        SPSR_EL1()     = ARBITRARY : bits(64);
        ELR_EL1()      = ARBITRARY : bits(64);
        if HaveEL(EL2) then
            SP_EL2()   = ARBITRARY : bits(64);
            SPSR_EL2() = ARBITRARY : bits(64);
            ELR_EL2()  = ARBITRARY : bits(64);
        end;
        // AArch32 special registers that are not architecturally mapped to AArch64 registers
        if HaveAArch32EL(EL1) then
            SPSR_fiq()[31:0] = ARBITRARY : bits(32);
            SPSR_irq()[31:0] = ARBITRARY : bits(32);
            SPSR_abt()[31:0] = ARBITRARY : bits(32);
            SPSR_und()[31:0] = ARBITRARY : bits(32);
        end;
        // External debug special registers
        DLR_EL0()   = ARBITRARY : bits(64);
        DSPSR_EL0() = ARBITRARY : bits(64);
        return;
    end;

</div>

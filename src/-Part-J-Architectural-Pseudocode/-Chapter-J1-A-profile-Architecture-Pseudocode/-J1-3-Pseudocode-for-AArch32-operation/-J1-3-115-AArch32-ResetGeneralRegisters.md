##### ​J1.3.115
AArch32_ResetGeneralRegisters

##### J1.3.115 AArch32_ResetGeneralRegisters

<div>

    // AArch32_ResetGeneralRegisters()
    // ===============================
    func AArch32_ResetGeneralRegisters()
    begin
        for i = 0 to 7 do
            R(i) = ARBITRARY : bits(32);
        end;
        for i = 8 to 12 do
            Rmode(i, M32_User) = ARBITRARY : bits(32);
            Rmode(i, M32_FIQ)  = ARBITRARY : bits(32);
        end;
        if HaveEL(EL2) then Rmode(13, M32_Hyp) = ARBITRARY : bits(32); end;   // No R14_hyp
        for i = 13 to 14 do
            Rmode(i, M32_User)  = ARBITRARY : bits(32);
            Rmode(i, M32_FIQ)   = ARBITRARY : bits(32);
            Rmode(i, M32_IRQ)   = ARBITRARY : bits(32);
            Rmode(i, M32_Svc)   = ARBITRARY : bits(32);
            Rmode(i, M32_Abort) = ARBITRARY : bits(32);
            Rmode(i, M32_Undef) = ARBITRARY : bits(32);
            if HaveEL(EL3) then Rmode(i, M32_Monitor) = ARBITRARY : bits(32); end;
        end;
        return;
    end;

</div>

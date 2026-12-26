##### ​J1.2.585 AArch64_CheckDAIFAccess

##### J1.2.585 AArch64_CheckDAIFAccess

<div>

    // AArch64_CheckDAIFAccess()
    // =========================
    // Check that an AArch64 MSR/MRS access to the DAIF flags is permitted.
    func AArch64_CheckDAIFAccess(field : PSTATEField)
    begin
        if field IN {PSTATEField_DAIFSet, PSTATEField_DAIFClr} then
            if (EffectivelyAtEL0InHost() ||
                  (EffectivelyAtEL0NotInHost() && SCTLR_EL1().UMA == ‘0’)) then
                AArch64_SystemAccessTraptoEL1orEL2(0x18);
            end;
        end;
    end;

</div>

##### ​J1.3.37
AArch32_GeneralExceptionsToAArch64

##### J1.3.37 AArch32_GeneralExceptionsToAArch64

<div>

    // AArch32_GeneralExceptionsToAArch64()
    // ====================================
    // Returns TRUE if exceptions normally routed to EL1 are being handled at an Exception
    // level using AArch64, because either EL1 is using AArch64 or TGE is in force and EL2
    // is using AArch64.
    func AArch32_GeneralExceptionsToAArch64() => boolean
    begin
        return ((PSTATE.EL == EL0 && !ELUsingAArch32(EL1)) ||
                (EL2Enabled() && !ELUsingAArch32(EL2) && HCR_EL2().TGE == ‘1’));
    end;

</div>

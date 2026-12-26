##### ​J1.2.591
AArch64_EL0ImpDefTrapToEL2

##### J1.2.591 AArch64_EL0ImpDefTrapToEL2

<div>

    // AArch64_EL0ImpDefTrapToEL2()
    // ============================
    // If HCR_EL2().TIDCP is 1 then EL0 access to an implementation-defined System register is
    // IMPLEMENTATION DEFINED, for each encoding, whether the access is trapped to EL2.
    // If it is not trapped it is UNDEFINED.
    // This function checks if the encoding is trapped to EL2.
    impdef func AArch64_EL0ImpDefTrapToEL2(op0 : bits(2), op1 : bits(3),
                                           crn : bits(4), crm : bits(4),
                                           op2 : bits(3), t : integer) => boolean
    begin
        return TRUE;
    end;

</div>

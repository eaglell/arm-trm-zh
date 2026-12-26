##### ​J1.2.592 AArch64_EL0ImpDefUndef

##### J1.2.592 AArch64_EL0ImpDefUndef

<div>

    // AArch64_EL0ImpDefUndef()
    // ========================
    // If HCR_EL2().TIDCP is 0 then EL0 access to an implementation-defined System register is
    // IMPLEMENTATION DEFINED, for each encoding, whether the access is performed, is UNDEFINED,
    // or is trapped by an IMPLEMENTATION DEFINED mechanism.
    // This function checks if the encoding is UNDEFINED if it is not trapped by an
    // IMPLEMENTATION DEFINED mechanism.
    impdef func AArch64_EL0ImpDefUndef(op0 : bits(2), op1 : bits(3),
                                       crn : bits(4), crm : bits(4),
                                       op2 : bits(3), t : integer) => boolean
    begin
        return TRUE;
    end;

</div>

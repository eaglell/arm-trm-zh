##### ​J1.2.590 AArch64_EL0ImpDefTrap

##### J1.2.590 AArch64_EL0ImpDefTrap

<div>

    // AArch64_EL0ImpDefTrap()
    // =======================
    // If HCR_EL2().TIDCP is 0 then EL0 access to an implementation-defined System register is
    // IMPLEMENTATION DEFINED, for each encoding, whether the access is performed, is UNDEFINED,
    // or is trapped by an IMPLEMENTATION DEFINED mechanism.
    // This function checks if the encoding is trapped by an IMPLEMENTATION DEFINED mechanism.
    impdef func AArch64_EL0ImpDefTrap(op0 : bits(2), op1 : bits(3),
                                      crn : bits(4), crm : bits(4),
                                      op2 : bits(3), t : integer) => boolean
    begin
        return TRUE;
    end;

</div>

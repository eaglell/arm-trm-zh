##### ​J1.2.593
AArch64_EL0SystemAccessImpDefTrap

##### J1.2.593 AArch64_EL0SystemAccessImpDefTrap

<div>

    // AArch64_EL0SystemAccessImpDefTrap()
    // ===================================
    // EL0 Trapped access to an implementation-defined System register when HCR_EL2().TIDCP is 0
    // and is trapped by IMPLEMENTATION DEFINED mechanism.
    impdef func AArch64_EL0SystemAccessImpDefTrap(op0 : bits(2), op1 : bits(3),
                                                  crn : bits(4), crm : bits(4),
                                                  op2 : bits(3), t : integer,
                                                  ec : integer)
    begin
        AArch64_SystemAccessTrap(EL2, ec);
    end;

</div>

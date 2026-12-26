##### ​J1.2.601
AArch64_ImpDefSysRegWrite128

##### J1.2.601 AArch64_ImpDefSysRegWrite128

<div>

    // AArch64_ImpDefSysRegWrite128()
    // ==============================
    // Write the contents of X[t], X[t+1] to an 128-bit implementation-defined System register.
    impdef func AArch64_ImpDefSysRegWrite128(op0 : bits(2), op1 : bits(3), crn : bits(4),
                                             crm : bits(4), op2 : bits(3),
                                             t : integer, t2 : integer)
    begin
        Undefined();
    end;

</div>

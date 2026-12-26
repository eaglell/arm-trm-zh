##### ​J1.2.599
AArch64_ImpDefSysRegRead128

##### J1.2.599 AArch64_ImpDefSysRegRead128

<div>

    // AArch64_ImpDefSysRegRead128()
    // =============================
    // Read from an 128-bit implementation-defined System register
    // and write the contents of the register to X[t], X[t+1].
    impdef func AArch64_ImpDefSysRegRead128(op0 : bits(2),
                                            op1 : bits(3), crn : bits(4),
                                            crm : bits(4), op2 : bits(3),
                                            t : integer, t2 : integer)
    begin
        Undefined();
    end;

</div>

##### ​J1.2.598 AArch64_ImpDefSysRegRead

##### J1.2.598 AArch64_ImpDefSysRegRead

<div>

    // AArch64_ImpDefSysRegRead()
    // ==========================
    // Read from an implementation-defined System register and write the contents of the register
    // to X[t].
    impdef func AArch64_ImpDefSysRegRead(op0 : bits(2), op1 : bits(3),
                                         crn : bits(4), crm : bits(4),
                                         op2 : bits(3), t : integer)
    begin
        Undefined();
    end;

</div>

##### ​J1.2.635 AArch64_SysRegWrite128

##### J1.2.635 AArch64_SysRegWrite128

<div>

    // AArch64_SysRegWrite128()
    // ========================
    // Read the contents of X[t] and X[t2] and write the contents to a 128-bit System register.
    impdef func AArch64_SysRegWrite128(op0 : bits(2), op1 : bits(3),
                                       crn : bits(4), crm : bits(4),
                                       op2 : bits(3), t : integer, t2 : integer)
    begin
        Unimplemented();
    end;

</div>

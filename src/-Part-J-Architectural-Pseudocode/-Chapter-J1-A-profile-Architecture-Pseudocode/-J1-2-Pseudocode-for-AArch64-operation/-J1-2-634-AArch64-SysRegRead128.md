##### ​J1.2.634 AArch64_SysRegRead128

##### J1.2.634 AArch64_SysRegRead128

<div>

    // AArch64_SysRegRead128()
    // =======================
    // Read from a 128-bit System register and write the contents of the register to X[t] and X[t2].
    impdef func AArch64_SysRegRead128(op0 : bits(2), op1 : bits(3),
                                      crn : bits(4), crm : bits(4),
                                      op2 : bits(3), t : integer, t2 : integer)
    begin
        Unimplemented();
    end;

</div>

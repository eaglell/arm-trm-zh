##### ​J1.2.606
AArch64_SysInstrWithResult

##### J1.2.606 AArch64_SysInstrWithResult

<div>

    // AArch64_SysInstrWithResult()
    // ============================
    // Execute a system instruction with read (result operand).
    // Writes the result of the instruction to X[t].
    impdef func AArch64_SysInstrWithResult(op0 : bits(2), op1 : bits(3),
                                           crn : bits(4), crm : bits(4),
                                           op2 : bits(3), t : integer)
    begin
        Unimplemented();
    end;

</div>

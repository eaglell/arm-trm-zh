##### ​J1.3.152 AArch32_SysRegWrite64

##### J1.3.152 AArch32_SysRegWrite64

<div>

    // AArch32_SysRegWrite64()
    // =======================
    // Read the contents of R[t] and R[t2] and write to a 64-bit AArch32 System register.
    impdef func AArch32_SysRegWrite64(cp_num : integer,
                                      instr : bits(32),
                                      t : integer,
                                      t2 : integer)
    begin
        let (-, el) : (boolean, bits(2)) = ELFromM32(PSTATE.M);
        let opc1 : bits(4) = instr[4+:4];
        let CRm : bits(4)  = instr[0+:4];
    end;

</div>

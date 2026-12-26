##### ​J1.3.151 AArch32_SysRegWrite

##### J1.3.151 AArch32_SysRegWrite

<div>

    // AArch32_SysRegWrite()
    // =====================
    // Read the contents of R[t] and write to a 32-bit AArch32 System register.
    impdef func AArch32_SysRegWrite(cp_num : integer, instr : bits(32), t : integer)
    begin
        let (-, el) : (boolean, bits(2)) = ELFromM32(PSTATE.M);
        let opc1 : bits(3) = instr[21+:3];
        let CRn : bits(4)  = instr[16+:4];
        let CRm : bits(4)  = instr[ 0+:4];
        let opc2 : bits(3) = instr[ 5+:3];
    end;

</div>

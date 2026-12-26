##### ​J1.3.148 AArch32_SysRegRead

##### J1.3.148 AArch32_SysRegRead

<div>

    // AArch32_SysRegRead()
    // ====================
    // Read from a 32-bit AArch32 System register and write the register’s contents to R[t].
    impdef func AArch32_SysRegRead(cp_num : integer, instr : bits(32), t : integer)
    begin
        let (-, el) : (boolean, bits(2)) = ELFromM32(PSTATE.M);
        let opc1 : bits(3) = instr[21+:3];
        let CRn : bits(4)  = instr[16+:4];
        let CRm : bits(4)  = instr[0+:4];
        let opc2 : bits(3) = instr[5+:3];
    end;

</div>

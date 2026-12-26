##### ​J1.3.149 AArch32_SysRegRead64

##### J1.3.149 AArch32_SysRegRead64

<div>

    // AArch32_SysRegRead64()
    // ======================
    // Read from a 64-bit AArch32 System register and write the register’s contents to R[t] and R[t2].
    impdef func AArch32_SysRegRead64(cp_num : integer, instr : bits(32), t : integer, t2 : integer)
    begin
        let (-, el) : (boolean, bits(2)) = ELFromM32(PSTATE.M);
        let opc1 : bits(4) = instr[4+:4];
        let CRm : bits(4)  = instr[0+:4];
    end;

</div>

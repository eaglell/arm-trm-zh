##### ​J1.3.153 AArch32_SysRegWriteM

##### J1.3.153 AArch32_SysRegWriteM

<div>

    // AArch32_SysRegWriteM()
    // ======================
    // Read a value from a virtual address and write it to an AArch32 System register.
    impdef func AArch32_SysRegWriteM(cp_num : integer, instr : bits(32), address : bits(32))
    begin
        let CRd : bits(4) = instr[15:12];
    end;

</div>

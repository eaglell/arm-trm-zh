##### ​J1.2.594
AArch64_ExecutingERETInstr

##### J1.2.594 AArch64_ExecutingERETInstr

<div>

    // AArch64_ExecutingERETInstr()
    // ============================
    // Returns TRUE if current instruction is ERET.
    func AArch64_ExecutingERETInstr() => boolean
    begin
        let instr : bits(32) = ThisInstr();
        return instr[31:12] == ‘11010110100111110000’;
    end;

</div>

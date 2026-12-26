##### ​J1.3.145
AArch32_ExecutingCP10or11Instr

##### J1.3.145 AArch32_ExecutingCP10or11Instr

<div>

    // AArch32_ExecutingCP10or11Instr()
    // ================================
    func AArch32_ExecutingCP10or11Instr() => boolean
    begin
        let instr : bits(32) =  ThisInstr();
        let instr_set : InstrSet = CurrentInstrSet();
        assert instr_set IN {InstrSet_A32, InstrSet_T32};
        if instr_set == InstrSet_A32 then
            return ((instr[27:24] == ‘1110’ || instr[27:25] == ‘110’) && instr[11:8] == ‘101x’);
        else // InstrSet_T32
            return (instr[31:28] == ‘111x’ && (instr[27:24] == ‘1110’ || instr[27:25] == ‘110’) &&
                    instr[11:8] == ‘101x’);
        end;
    end;

</div>

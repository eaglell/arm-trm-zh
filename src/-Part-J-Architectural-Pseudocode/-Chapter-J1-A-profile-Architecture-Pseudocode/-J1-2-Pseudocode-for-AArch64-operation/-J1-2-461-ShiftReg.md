##### ​J1.2.461 ShiftReg

##### J1.2.461 ShiftReg

<div>

    // ShiftReg()
    // ==========
    // Perform shift of a register operand
    func ShiftReg{N}(reg : integer, shiftype : ShiftType, amount : integer) => bits(N)
    begin
        var result : bits(N) = X{N}(reg);
        case shiftype of
            when ShiftType_LSL => result = LSL(result, amount);
            when ShiftType_LSR => result = LSR(result, amount);
            when ShiftType_ASR => result = ASR(result, amount);
            when ShiftType_ROR => result = ROR(result, amount);
        end;
        return result;
    end;

</div>

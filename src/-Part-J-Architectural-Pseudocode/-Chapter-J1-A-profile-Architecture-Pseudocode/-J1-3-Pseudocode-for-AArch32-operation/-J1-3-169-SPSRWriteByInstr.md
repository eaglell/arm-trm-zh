##### ​J1.3.169 SPSRWriteByInstr

##### J1.3.169 SPSRWriteByInstr

<div>

    // SPSRWriteByInstr()
    // ==================
    func SPSRWriteByInstr(value : bits(32), bytemask : bits(4))
    begin
        var new_spsr : bits(32) = SPSR_curr();
        if bytemask[3] == ‘1’ then
            new_spsr[31:24] = value[31:24];  // N, Z, C, V, Q flags, IT[1:0],J bits
        end;
        if bytemask[2] == ‘1’ then
            new_spsr[23:16] = value[23:16];  // IL bit, GE[3:0] flags
        end;
        if bytemask[1] == ‘1’ then
            new_spsr[15:8] = value[15:8];    // IT[7:2] bits, E bit, A interrupt mask
        end;
        if bytemask[0] == ‘1’ then
            new_spsr[7:0] = value[7:0];      // I, F interrupt masks, T bit, Mode bits
        end;
        SPSR_curr() = new_spsr;              // UNPREDICTABLE if User or System mode
        return;
    end;

</div>

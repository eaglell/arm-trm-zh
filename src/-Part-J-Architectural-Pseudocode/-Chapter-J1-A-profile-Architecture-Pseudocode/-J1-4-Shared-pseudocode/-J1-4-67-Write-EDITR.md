##### ​J1.4.67 Write_EDITR

##### J1.4.67 Write_EDITR

<div>

    // Write_EDITR()
    // =============
    // Called on writes to debug register 0x084.
    func Write_EDITR(memory_mapped : boolean, value : bits(32))
    begin
        if EDSCR().ERR == ‘1’ then return; end;         // Error flag set: ignore write
        if !Halted() then return; end;                  // Non-debug state: ignore write
        if EDSCR().ITE == ‘0’ || EDSCR().MA == ‘1’ then
            EDSCR().ITO = ‘1’;
            EDSCR().ERR = ‘1’;                          // Overrun condition: block write
            return;
        end;
        // ITE indicates whether the PE is ready to accept another instruction; the PE
        // may support multiple outstanding instructions. Unlike the “InstrCompl” flag in [v7A] there
        // is no indication that the pipeline is empty (all instructions have completed). In this
        // pseudocode, the assumption is that only one instruction can be executed at a time,
        // meaning ITE acts like “InstrCompl”.
        EDSCR().ITE = ‘0’;
        if !UsingAArch32() then
            ExecuteA64(value);
        else
            ExecuteT32(
                value[15:0],    // Halfword1
                value[31:16]);  // Halfword2
        end;
        EDSCR().ITE = ‘1’;
        return;
    end;

</div>

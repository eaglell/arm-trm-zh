##### ​J1.4.62 Read_DBGDTRTX_EL0

##### J1.4.62 Read_DBGDTRTX_EL0

<div>

    // Read_DBGDTRTX_EL0()
    // ===================
    // Called on reads of debug register 0x08C.
    func Read_DBGDTRTX_EL0(memory_mapped : boolean) => bits(32)
    begin
        let underrun : boolean = (EDSCR().TXfull == ‘0’ ||
                                  (Halted() && EDSCR().MA == ‘1’ && EDSCR().ITE == ‘0’));
        let value : bits(32)   = if underrun then ARBITRARY : bits(32) else DTRTX;
        if EDSCR().ERR == ‘1’ then return value; end;       // Error flag set: no side-effects
        if underrun then
            EDSCR().TXU = ‘1’;
            EDSCR().ERR = ‘1’;                              // Underrun condition: block side-effects
            return value;                                   // Return UNKNOWN
        end;
        EDSCR().TXfull = ‘0’;
        if Halted() && EDSCR().MA == ‘1’ then
            EDSCR().ITE = ‘0’;                              // See comments in Write_EDITR()
            if !UsingAArch32() then
                ExecuteA64(0xB8404401[31:0]);               // A64 “LDR W1,[X0],#4”
            else
                // T32 “LDR R1,[R0],#4”
                ExecuteT32(
                    0xF850[15:0],   // Halfword1
                    0x1B04[15:0]);  // Halfword2
            end;
            // If the load aborts, the Data Abort exception is taken and EDSCR.ERR is set to 1
            if EDSCR().ERR == ‘1’ then
                EDSCR().TXfull = ARBITRARY : bit;
                DBGDTRTX_EL0() = ARBITRARY : bits(64);
            else
                if !UsingAArch32() then
                    ExecuteA64(0xD5130501[31:0]);           // A64 “MSR DBGDTRTX_EL0,X1”
                else
                    // T32 “MSR DBGDTRTXint,R1”
                    ExecuteT32(
                        0xEE00[15:0],   // Halfword1
                        0x1E15[15:0]);  // Halfword2
                end;
                // “MSR DBGDTRTX_EL0,X1” calls Write_DBGDTR_EL0() which sets TXfull.
                assert EDSCR().TXfull == ‘1’;
            end;
            if !UsingAArch32() then
                X{64}(1) = ARBITRARY : bits(64);
            else
                R(1) = ARBITRARY : bits(32);
            end;
            EDSCR().ITE = ‘1’;                                // See comments in Write_EDITR()
        end;
        return value;
    end;

</div>

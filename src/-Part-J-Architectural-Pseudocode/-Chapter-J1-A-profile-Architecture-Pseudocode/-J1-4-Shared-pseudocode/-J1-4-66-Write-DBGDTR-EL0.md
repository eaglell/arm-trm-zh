##### ​J1.4.66 Write_DBGDTR_EL0

##### J1.4.66 Write_DBGDTR_EL0

<div>

    // Write_DBGDTR_EL0()
    // ==================
    // System register writes to DBGDTR_EL0, DBGDTRTX_EL0 (AArch64) and DBGDTRTXint (AArch32)
    func Write_DBGDTR_EL0{N}(value_in : bits(N))
    begin
        var value : bits(N) = value_in;
        // For MSR DBGDTRTX_EL0,<Rt>  N=32, value=X[t]<31:0>, X[t]<63:32> is ignored
        // For MSR DBGDTR_EL0,<Xt>    N=64, value=X[t]<63:0>
        assert N IN {32, 64};
        if EDSCR().TXfull == ‘1’ then
            value = ARBITRARY : bits(N);
        end;
        // On a 64-bit write, implement a half-duplex channel
        if N == 64 then DTRRX = value[63:32]; end;
        DTRTX = value[31:0];        // 32-bit or 64-bit write
        EDSCR().TXfull = ‘1’;
        return;
    end;

</div>

##### ​J1.4.153 SetPCSRActive

##### J1.4.153 SetPCSRActive

<div>

    // SetPCSRActive()
    // ===============
    // Sets PC Sample-based Profiling to active state.
    func SetPCSRActive()
    begin
        if PMPCSCTL().IMP == ‘1’ then
            PMPCSCTL().EN = ‘1’;
        // If PMPCSCTL.IMP reads as `0b0`, then PMPCSCTL.EN is RES0, and it is
        // IMPLEMENTATION DEFINED whether PSCR is suspended or active at reset.
        end;
    end;

</div>

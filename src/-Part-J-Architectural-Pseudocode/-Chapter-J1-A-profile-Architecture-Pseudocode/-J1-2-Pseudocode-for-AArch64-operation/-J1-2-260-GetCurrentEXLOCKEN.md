##### ​J1.2.260 GetCurrentEXLOCKEN

##### J1.2.260 GetCurrentEXLOCKEN

<div>

    // GetCurrentEXLOCKEN()
    // ====================
    readonly func GetCurrentEXLOCKEN() => boolean
    begin
        if Halted() || Restarting() then
            return FALSE;
        end;
        case PSTATE.EL of
            when EL0 =>
                unreachable;
            when EL1 =>
                return GCSCR_EL1().EXLOCKEN == ‘1’;
            when EL2 =>
                return GCSCR_EL2().EXLOCKEN == ‘1’;
            when EL3 =>
                return GCSCR_EL3().EXLOCKEN == ‘1’;
        end;
    end;

</div>

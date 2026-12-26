##### ​J1.2.255
GCSReturnValueCheckEnabled

##### J1.2.255 GCSReturnValueCheckEnabled

<div>

    // GCSReturnValueCheckEnabled()
    // ============================
    // Returns TRUE if the Guarded Control Stack has return value
    // checking enabled at the current Exception level.
    func GCSReturnValueCheckEnabled(el : bits(2)) => boolean
    begin
        if UsingAArch32() then
            return FALSE;
        end;
        case el of
            when EL0 => return GCSCRE0_EL1().RVCHKEN == ‘1’;
            when EL1 => return GCSCR_EL1().RVCHKEN == ‘1’;
            when EL2 => return GCSCR_EL2().RVCHKEN == ‘1’;
            when EL3 => return GCSCR_EL3().RVCHKEN == ‘1’;
        end;
    end;

</div>

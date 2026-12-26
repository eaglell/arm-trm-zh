##### ​J1.2.249 GCSPCRSelected

##### J1.2.249 GCSPCRSelected

<div>

    // GCSPCRSelected()
    // ================
    // Returns TRUE if the Guarded Control Stack is PCR selected
    // at the provided Exception level.
    func GCSPCRSelected(el : bits(2)) => boolean
    begin
        case el of
            when EL0 => return GCSCRE0_EL1().PCRSEL == ‘1’;
            when EL1 => return GCSCR_EL1().PCRSEL == ‘1’;
            when EL2 => return GCSCR_EL2().PCRSEL == ‘1’;
            when EL3 => return GCSCR_EL3().PCRSEL == ‘1’;
        end;
        unreachable;
        return TRUE;
    end;

</div>

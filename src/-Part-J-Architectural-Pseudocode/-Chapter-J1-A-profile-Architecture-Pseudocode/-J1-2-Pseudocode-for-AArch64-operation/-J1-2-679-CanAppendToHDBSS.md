##### ​J1.2.679 CanAppendToHDBSS

##### J1.2.679 CanAppendToHDBSS

<div>

    // CanAppendToHDBSS()
    // ==================
    // Return TRUE if HDBSS can be appended.
    readonly func CanAppendToHDBSS() => boolean
    begin
        if !IsFeatureImplemented(FEAT_HDBSS) then
            return FALSE;
        end;
        assert EL2Enabled();
        // The PE cannot append entries to the HDBSS if HDBSSPROD_EL2.FSC is
        // any other value than 0b000000, or HDBSS buffer is full.
        if ((UInt(HDBSSPROD_EL2().INDEX) >= ((2 ^ (UInt(HDBSSBR_EL2().SZ) + 12)) DIV 8)) ||
             (HDBSSPROD_EL2().FSC != ‘000000’)) then
            return FALSE;
        else
            return TRUE;
        end;
    end;

</div>

##### ​J1.4.149 PCSRSuspended

##### J1.4.149 PCSRSuspended

<div>

    // PCSRSuspended()
    // ===============
    // Returns TRUE if PC Sample-based Profiling is suspended, and FALSE otherwise.
    func PCSRSuspended() => boolean
    begin
        if IsFeatureImplemented(FEAT_PMUv3_SS) && PMPCSCTL().SS == ‘1’ then
            return FALSE;
        end;
        if IsFeatureImplemented(FEAT_PCSRv8p9) && PMPCSCTL().IMP == ‘1’ then
            return PMPCSCTL().EN == ‘0’;
        end;
        return ImpDefBool(“PCSR is suspended”);
    end;

</div>

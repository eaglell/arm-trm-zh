##### ​J1.2.664 ResTLBITTL

##### J1.2.664 ResTLBITTL

<div>

    // ResTLBITTL()
    // ============
    // Determine whether the TTL field in TLBI instructions that do not apply
    // to a range of addresses contains a reserved value
    func ResTLBITTL(ttl : bits(4)) => boolean
    begin
        case ttl of
            when ‘00xx’ => return TRUE;
            when ‘0100’ => return !IsFeatureImplemented(FEAT_LPA2);
            when ‘1000’ => return TRUE;
            when ‘1001’ => return !IsFeatureImplemented(FEAT_LPA2);
            when ‘1100’ => return TRUE;
            otherwise   => return FALSE;
        end;
    end;

</div>

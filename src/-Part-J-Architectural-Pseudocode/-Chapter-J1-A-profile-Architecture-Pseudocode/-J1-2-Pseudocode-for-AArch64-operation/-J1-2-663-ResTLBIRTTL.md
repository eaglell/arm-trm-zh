##### ​J1.2.663 ResTLBIRTTL

##### J1.2.663 ResTLBIRTTL

<div>

    // ResTLBIRTTL()
    // =============
    // Determine whether the TTL field in TLBI instructions that do apply
    // to a range of addresses contains a reserved value
    func ResTLBIRTTL(tg : bits(2), ttl : bits(2)) => boolean
    begin
        case ttl of
            when ‘00’ => return TRUE;
            when ‘01’ => return DecodeTLBITG(tg) == TGx_16KB && !IsFeatureImplemented(FEAT_LPA2);
            otherwise => return FALSE;
        end;
    end;

</div>

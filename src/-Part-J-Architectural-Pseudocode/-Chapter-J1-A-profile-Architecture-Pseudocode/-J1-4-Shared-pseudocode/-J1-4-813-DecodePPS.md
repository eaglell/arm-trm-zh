##### ​J1.4.813 DecodePPS

##### J1.4.813 DecodePPS

<div>

    // DecodePPS()
    // ===========
    // Size of region protected by the GPT, in bits.
    readonly func DecodePPS() => AddressSize
    begin
        case GPCCR_EL3().[PPS3, PPS] of
            when ‘0000’ =>
                return 32;
            when ‘0001’ =>
                return 36;
            when ‘0010’ =>
                return 40;
            when ‘0011’ =>
                return 42;
            when ‘0100’ =>
                return 44;
            when ‘0101’ =>
                return 48;
            when ‘0110’ =>
                return 52;
            when ‘0111’ =>
                assert IsFeatureImplemented(FEAT_RME_GPC3);
                return 56;
            when ‘1000’ =>
                assert IsFeatureImplemented(FEAT_RME_GPC3);
                return 46;
            when ‘1001’ =>
                assert IsFeatureImplemented(FEAT_RME_GPC3);
                return 47;
            otherwise =>
                unreachable;
        end;
    end;

</div>

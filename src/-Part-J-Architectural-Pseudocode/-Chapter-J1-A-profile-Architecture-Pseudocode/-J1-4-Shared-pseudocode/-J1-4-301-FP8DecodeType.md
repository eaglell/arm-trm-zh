##### ​J1.4.301 FP8DecodeType

##### J1.4.301 FP8DecodeType

<div>

    // FP8DecodeType()
    // ===============
    // Decode the FP8 format encoded in F8S1, F8S2 or F8D field in FPMR
    func FP8DecodeType(f8format : bits(3)) => FP8Type
    begin
        case f8format of
            when ‘000’ => return FP8Type_OFP8_E5M2;
            when ‘001’ => return FP8Type_OFP8_E4M3;
            otherwise  => return FP8Type_UNSUPPORTED;
        end;
    end;

</div>

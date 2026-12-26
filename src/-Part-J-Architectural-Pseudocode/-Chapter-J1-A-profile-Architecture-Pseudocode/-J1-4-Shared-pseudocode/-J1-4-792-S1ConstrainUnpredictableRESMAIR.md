##### ​J1.4.792
S1ConstrainUnpredictableRESMAIR

##### J1.4.792 S1ConstrainUnpredictableRESMAIR

<div>

    // S1ConstrainUnpredictableRESMAIR()
    // =================================
    // Determine whether a reserved value occupies MAIR_ELx.AttrN
    readonly func S1ConstrainUnpredictableRESMAIR(attr : bits(8), s1aarch64 : boolean) => boolean
    begin
        case attr of
            when ‘0000xx01’ =>
                return !(s1aarch64 && IsFeatureImplemented(FEAT_XS));
            when ‘0000xxxx’ =>
                return attr[1:0] != ‘00’;
            when ‘01000000’ =>
                return !(s1aarch64 && IsFeatureImplemented(FEAT_XS));
            when ‘10100000’ =>
                return !(s1aarch64 && IsFeatureImplemented(FEAT_XS));
            when ‘11110000’ =>
                return !(s1aarch64 && IsFeatureImplemented(FEAT_MTE2));
            when ‘xxxx0000’ =>
                return TRUE;
            otherwise =>
                return FALSE;
        end;
    end;

</div>

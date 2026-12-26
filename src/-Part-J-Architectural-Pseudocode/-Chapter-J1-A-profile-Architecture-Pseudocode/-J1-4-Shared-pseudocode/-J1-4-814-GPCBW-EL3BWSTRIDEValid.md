##### ​J1.4.814 GPCBW_EL3BWSTRIDEValid

##### J1.4.814 GPCBW_EL3BWSTRIDEValid

<div>

    // GPCBW_EL3BWSTRIDEValid()
    // ========================
    // Returns whether the current GPCBW_EL3.BWSTRIDE value is valid
    readonly func GPCBW_EL3BWSTRIDEValid() => boolean
    begin
        assert IsFeatureImplemented(FEAT_RME_GPC3);
        return GPCBW_EL3().BWSTRIDE IN {
            ‘00000’,
            ‘00010’,
            ‘00100’,
            ‘00110’,
            ‘00111’,
            ‘01000’,
            ‘01001’,
            ‘01010’,
            ‘10000’
        };
    end;

</div>

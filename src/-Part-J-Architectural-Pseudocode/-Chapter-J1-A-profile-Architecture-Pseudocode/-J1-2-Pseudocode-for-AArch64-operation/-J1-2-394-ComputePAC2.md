##### ​J1.2.394 ComputePAC2

##### J1.2.394 ComputePAC2

<div>

    // ComputePAC2()
    // =============
    func ComputePAC2(data : bits(64), modifier1 : bits(64), modifier2 : bits(64),
                     key0 : bits(64), key1 : bits(64)) => bits(64)
    begin
        if IsFeatureImplemented(FEAT_PACIMP) then
            return ComputePAC2IMPDEF(data, modifier1, modifier2, key0, key1);
        end;
        if IsFeatureImplemented(FEAT_PACQARMA3) then
            let isqarma3 : boolean = TRUE;
            return ComputePAC2QARMA(data, modifier1, modifier2, key0, key1, isqarma3);
        end;
        if IsFeatureImplemented(FEAT_PACQARMA5) then
            let isqarma3 : boolean = FALSE;
            return ComputePAC2QARMA(data, modifier1, modifier2, key0, key1, isqarma3);
        end;
        unreachable;
    end;

</div>

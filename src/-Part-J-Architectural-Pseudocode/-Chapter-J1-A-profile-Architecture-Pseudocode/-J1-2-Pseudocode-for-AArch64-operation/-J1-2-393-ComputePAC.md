##### ​J1.2.393 ComputePAC

##### J1.2.393 ComputePAC

<div>

    // ComputePAC()
    // ============
    func ComputePAC(data : bits(64), modifier : bits(64), key0 : bits(64), key1 : bits(64)) => bits(64)
    begin
        if IsFeatureImplemented(FEAT_PACIMP) then
            return ComputePACIMPDEF(data, modifier, key0, key1);
        end;
        if IsFeatureImplemented(FEAT_PACQARMA3) then
            let isqarma3 : boolean = TRUE;
            return ComputePACQARMA(data, modifier, key0, key1, isqarma3);
        end;
        if IsFeatureImplemented(FEAT_PACQARMA5) then
            let isqarma3 : boolean = FALSE;
            return ComputePACQARMA(data, modifier, key0, key1, isqarma3);
        end;
        unreachable;
    end;

</div>

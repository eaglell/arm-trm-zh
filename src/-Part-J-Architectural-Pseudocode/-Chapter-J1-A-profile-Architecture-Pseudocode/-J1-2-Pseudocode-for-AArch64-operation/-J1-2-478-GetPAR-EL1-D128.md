##### ​J1.2.478 GetPAR_EL1_D128

##### J1.2.478 GetPAR_EL1_D128

<div>

    // GetPAR_EL1_D128()
    // =================
    // Query the PAR_EL1.D128 field
    func GetPAR_EL1_D128() => bit
    begin
        return if IsFeatureImplemented(FEAT_D128) then PAR_EL1().D128 else ‘0’;
    end;

</div>

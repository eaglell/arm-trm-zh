##### ​J1.2.541 MaxImplementedVL

##### J1.2.541 MaxImplementedVL

<div>

    // MaxImplementedVL()
    // ==================
    readonly func MaxImplementedVL() => integer
    begin
        let max_vl : integer = ImpDefInt(“Max implemented VL”);
        if IsFeatureImplemented(FEAT_SME_FA64) then
            let max_svl : integer = ImpDefInt(“Max implemented SVL”);
            return Max(max_vl, max_svl);
        end;
        return max_vl;
    end;

</div>

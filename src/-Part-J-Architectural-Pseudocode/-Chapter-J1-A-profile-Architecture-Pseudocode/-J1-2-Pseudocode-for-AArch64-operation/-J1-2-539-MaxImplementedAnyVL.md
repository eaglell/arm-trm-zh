##### ​J1.2.539 MaxImplementedAnyVL

##### J1.2.539 MaxImplementedAnyVL

<div>

    // MaxImplementedAnyVL()
    // =====================
    readonly func MaxImplementedAnyVL() => integer
    begin
        if IsFeatureImplemented(FEAT_SME) && IsFeatureImplemented(FEAT_SVE) then
            return Max(MaxImplementedVL(), MaxImplementedSVL());
        end;
        if IsFeatureImplemented(FEAT_SME) then
            return MaxImplementedSVL();
        end;
        return MaxImplementedVL();
    end;

</div>

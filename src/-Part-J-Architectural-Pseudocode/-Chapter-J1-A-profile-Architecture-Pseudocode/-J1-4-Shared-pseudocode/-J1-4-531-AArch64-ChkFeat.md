##### ​J1.4.531 AArch64_ChkFeat

##### J1.4.531 AArch64_ChkFeat

<div>

    // AArch64_ChkFeat()
    // =================
    // Indicates the status of some features
    func AArch64_ChkFeat(feat_select : bits(64)) => bits(64)
    begin
        var feat_en : bits(64) = Zeros{64};
        feat_en[0] = if IsFeatureImplemented(FEAT_GCS) && GCSEnabled(PSTATE.EL) then ‘1’ else ‘0’;
        return feat_select AND NOT(feat_en);
    end;

</div>

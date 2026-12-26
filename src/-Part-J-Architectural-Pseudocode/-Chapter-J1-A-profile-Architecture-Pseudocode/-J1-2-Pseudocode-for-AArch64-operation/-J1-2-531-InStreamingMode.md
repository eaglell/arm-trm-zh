##### ​J1.2.531 InStreamingMode

##### J1.2.531 InStreamingMode

<div>

    // InStreamingMode()
    // =================
    func InStreamingMode() => boolean
    begin
        return IsFeatureImplemented(FEAT_SME) && PSTATE.SM == ‘1’;
    end;

</div>

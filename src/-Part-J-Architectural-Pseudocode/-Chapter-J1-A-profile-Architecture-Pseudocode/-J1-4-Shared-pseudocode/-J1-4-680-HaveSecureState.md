##### ​J1.4.680 HaveSecureState

##### J1.4.680 HaveSecureState

<div>

    // HaveSecureState()
    // =================
    // Return TRUE if Secure State is supported.
    readonly func HaveSecureState() => boolean
    begin
        return IsFeatureImplemented(FEAT_Secure);
    end;

</div>

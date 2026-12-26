##### ​J1.4.677 HaveAArch64

##### J1.4.677 HaveAArch64

<div>

    // HaveAArch64()
    // =============
    // Return TRUE if the highest Exception level is using AArch64 state.
    readonly func HaveAArch64() => boolean
    begin
        return (IsFeatureImplemented(FEAT_AA64EL0)
                || IsFeatureImplemented(FEAT_AA64EL1)
                || IsFeatureImplemented(FEAT_AA64EL2)
                || IsFeatureImplemented(FEAT_AA64EL3)
                );
    end;

</div>

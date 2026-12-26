##### ​J1.4.675 HaveAArch32

##### J1.4.675 HaveAArch32

<div>

    // HaveAArch32()
    // =============
    // Return TRUE if AArch32 state is supported from at least EL0.
    readonly func HaveAArch32() => boolean
    begin
        return IsFeatureImplemented(FEAT_AA32EL0);
    end;

</div>

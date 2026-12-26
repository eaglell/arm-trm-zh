##### ​J1.4.848 HasUnprivileged

##### J1.4.848 HasUnprivileged

<div>

    // HasUnprivileged()
    // =================
    // Returns whether a translation regime serves EL0 as well as a higher EL
    readonly func HasUnprivileged(regime : Regime) => boolean
    begin
        return (regime IN {
            Regime_EL20,
            Regime_EL30,
            Regime_EL10
        });
    end;

</div>

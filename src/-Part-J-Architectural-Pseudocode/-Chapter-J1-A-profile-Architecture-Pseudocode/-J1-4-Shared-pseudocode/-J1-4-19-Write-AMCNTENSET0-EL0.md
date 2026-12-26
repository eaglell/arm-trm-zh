##### ​J1.4.19 Write_AMCNTENSET0_EL0

##### J1.4.19 Write_AMCNTENSET0_EL0

<div>

    // Write_AMCNTENSET0_EL0()
    // =======================
    // System register write to AMCNTENSET0_EL0.
    func Write_AMCNTENSET0_EL0(value_in : bits(64))
    begin
        AMCNTENSET0_EL0().P = AMCNTENSET0_EL0().P OR value_in[0 +: NUM_AMU_CG0_MONITORS];
    end;

</div>

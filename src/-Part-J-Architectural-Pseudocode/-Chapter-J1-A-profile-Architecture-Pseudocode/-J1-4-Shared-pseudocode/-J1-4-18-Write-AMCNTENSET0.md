##### ​J1.4.18 Write_AMCNTENSET0

##### J1.4.18 Write_AMCNTENSET0

<div>

    // Write_AMCNTENSET0()
    // ===================
    // System register write to AMCNTENSET0.
    func Write_AMCNTENSET0(value_in : bits(32))
    begin
        AMCNTENSET0().P = AMCNTENSET0().P OR value_in[0 +: NUM_AMU_CG0_MONITORS];
    end;

</div>

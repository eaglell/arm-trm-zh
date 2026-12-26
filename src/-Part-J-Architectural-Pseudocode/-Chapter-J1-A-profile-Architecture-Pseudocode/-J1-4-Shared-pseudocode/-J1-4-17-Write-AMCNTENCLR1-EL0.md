##### ​J1.4.17 Write_AMCNTENCLR1_EL0

##### J1.4.17 Write_AMCNTENCLR1_EL0

<div>

    // Write_AMCNTENCLR1_EL0()
    // =======================
    // System register write to AMCNTENCLR1_EL0.
    func Write_AMCNTENCLR1_EL0(value_in : bits(64))
    begin
        assert NUM_AMU_CG1_MONITORS <= 16;
        let implemented : bits(16) = G1ActivityMonitorImplementedMask();
        AMCNTENCLR1_EL0().P = (AMCNTENCLR1_EL0().P AND NOT
                               (ZeroExtend{16}(value_in[0 +: NUM_AMU_CG1_MONITORS]) AND implemented));
    end;

</div>

##### ​J1.4.21 Write_AMCNTENSET1_EL0

##### J1.4.21 Write_AMCNTENSET1_EL0

<div>

    // Write_AMCNTENSET1_EL0()
    // =======================
    // System register write to AMCNTENSET1_EL0.
    func Write_AMCNTENSET1_EL0(value_in : bits(64))
    begin
        assert NUM_AMU_CG1_MONITORS <= 16;
        let implemented : bits(16) = G1ActivityMonitorImplementedMask();
        AMCNTENSET1_EL0().P = (AMCNTENSET1_EL0().P OR
                               (ZeroExtend{16}(value_in[0 +: NUM_AMU_CG1_MONITORS]) AND implemented));
    end;

</div>

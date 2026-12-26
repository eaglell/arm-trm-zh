##### ​J1.4.20 Write_AMCNTENSET1

##### J1.4.20 Write_AMCNTENSET1

<div>

    // Write_AMCNTENSET1()
    // ===================
    // System register write to AMCNTENSET1.
    func Write_AMCNTENSET1(value_in : bits(32))
    begin
        assert NUM_AMU_CG1_MONITORS <= 16;
        let implemented : bits(16) = G1ActivityMonitorImplementedMask();
        AMCNTENSET1().P = (AMCNTENSET1().P OR
                           (ZeroExtend{16}(value_in[0 +: NUM_AMU_CG1_MONITORS]) AND implemented));
    end;

</div>

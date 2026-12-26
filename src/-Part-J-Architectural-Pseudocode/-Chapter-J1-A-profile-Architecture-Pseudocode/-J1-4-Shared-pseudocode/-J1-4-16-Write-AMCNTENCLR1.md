##### ​J1.4.16 Write_AMCNTENCLR1

##### J1.4.16 Write_AMCNTENCLR1

<div>

    // Write_AMCNTENCLR1()
    // ===================
    // System register write to AMCNTENCLR1.
    func Write_AMCNTENCLR1(value_in : bits(32))
    begin
        assert NUM_AMU_CG1_MONITORS <= 16;
        let implemented : bits(16) = G1ActivityMonitorImplementedMask();
        AMCNTENCLR1().P = (AMCNTENCLR1().P AND NOT
                           (ZeroExtend{16}(value_in[0 +: NUM_AMU_CG1_MONITORS]) AND implemented));
    end;

</div>

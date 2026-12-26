##### ​J1.3.171 SelectInstrSet

##### J1.3.171 SelectInstrSet

<div>

    // SelectInstrSet()
    // ================
    func SelectInstrSet(iset : InstrSet)
    begin
        assert CurrentInstrSet() IN {InstrSet_A32, InstrSet_T32};
        assert iset IN {InstrSet_A32, InstrSet_T32};
        PSTATE.T = if iset == InstrSet_A32 then ‘0’ else ‘1’;
        return;
    end;

</div>

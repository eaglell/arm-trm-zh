##### ​J1.4.106 EffectiveEPMN

##### J1.4.106 EffectiveEPMN

<div>

    // EffectiveEPMN()
    // ===============
    // Returns the Effective value of PMCCR.EPMN.
    func EffectiveEPMN() => bits(5)
    begin
        let counters : integer = NUM_PMU_COUNTERS;
        var epmn_bits : bits(5);
        if IsFeatureImplemented(FEAT_PMUv3_EXTPMN) then
            epmn_bits = PMCCR().EPMN;
            if UInt(epmn_bits) > counters then
                (-, epmn_bits) = ConstrainUnpredictableBits{5}(Unpredictable_RES_EPMN);
            end;
        else
            epmn_bits = counters[4:0];
        end;
        return epmn_bits;
    end;

</div>

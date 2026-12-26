##### ​J1.4.764 Write_TRCCLAIMSET

##### J1.4.764 Write_TRCCLAIMSET

<div>

    // Write_TRCCLAIMSET()
    // ===================
    // System register write to TRCCLAIMSET.
    func Write_TRCCLAIMSET(value_in : bits(64))
    begin
        assert NUM_TRC_CLAIM_TAGS <= 32;
        TRCClaimTags = TRCClaimTags OR ZeroExtend{32}(value_in[0 +: NUM_TRC_CLAIM_TAGS]);
    end;

</div>

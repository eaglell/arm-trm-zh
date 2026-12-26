##### ​J1.4.763 Write_TRCCLAIMCLR

##### J1.4.763 Write_TRCCLAIMCLR

<div>

    // Write_TRCCLAIMCLR()
    // ===================
    // System register write to TRCCLAIMCLR.
    func Write_TRCCLAIMCLR(value_in : bits(64))
    begin
        assert NUM_TRC_CLAIM_TAGS <= 32;
        TRCClaimTags = TRCClaimTags AND NOT ZeroExtend{32}(value_in[0 +: NUM_TRC_CLAIM_TAGS]);
    end;

</div>

##### ​J1.2.9 BRBEFreeze

##### J1.2.9 BRBEFreeze

<div>

    // BRBEFreeze()
    // ============
    // Generates BRBE freeze event.
    func BRBEFreeze()
    begin
        BRBFCR_EL1().PAUSED = ‘1’;
        BRBTS_EL1() = GetTimestamp(BRBETimeStamp());
    end;

</div>

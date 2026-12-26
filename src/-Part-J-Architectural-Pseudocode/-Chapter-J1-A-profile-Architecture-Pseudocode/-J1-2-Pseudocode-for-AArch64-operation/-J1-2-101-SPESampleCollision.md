##### ​J1.2.101 SPESampleCollision

##### J1.2.101 SPESampleCollision

<div>

    // SPESampleCollision()
    // ====================
    // Called when there is an SPE sample collision.
    func SPESampleCollision()
    begin
        // Sample collision with the previous sample
        PMUEvent(PMU_EVENT_SAMPLE_COLLISION);
        let target_el : bits(2)  = DefaultSPEEvent();
        PMBSR_EL(target_el).COLL = ‘1’;
    end;

</div>

##### ​J1.2.193 WatchpointFARNotPrecise

##### J1.2.193 WatchpointFARNotPrecise

<div>

    // WatchpointFARNotPrecise()
    // =========================
    // Returns TRUE If the lowest watchpointed address that is higher than or equal to the address
    // recorded in EDWAR might not have been accessed by the instruction, other than the CONSTRAINED
    // UNPREDICTABLE condition of watchpoint matching a range of addresses with lowest address 16 bytes
    // rounded down and upper address rounded up to nearest 16 byte multiple,
    // FALSE otherwise.
    impdef func WatchpointFARNotPrecise(fault : FaultRecord) => boolean
    begin
        if IsFeatureImplemented(FEAT_SVE) || IsFeatureImplemented(FEAT_SME) then
            return fault.watchptinfo.maybe_false_match;
        end;
        return FALSE;
    end;

</div>

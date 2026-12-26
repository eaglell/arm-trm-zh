##### ​J1.2.81 SPEFilterByLatency

##### J1.2.81 SPEFilterByLatency

<div>

    // SPEFilterByLatency()
    // ====================
    // Carries out filtering by latency.
    func SPEFilterByLatency(total_latency : integer) => boolean
    begin
        let is_lat : boolean = (total_latency >= UInt(PMSLATFR_EL1().MINLAT));
        if is_lat then PMUEvent(PMU_EVENT_SAMPLE_FEED_LAT); end;
        var is_rejected_latency : boolean = FALSE;
        if PMSFCR_EL1().FL == ‘1’ then
            // Filtering by latency is enabled
            if !IsZero(PMSLATFR_EL1().MINLAT) then
                // Not a CONSTRAINED UNPREDICTABLE case
                is_rejected_latency = is_rejected_latency || !is_lat;
            else
                is_rejected_latency = ConstrainUnpredictableBool(Unpredictable_BADPMSFCR);
            end;
        end;
        return is_rejected_latency;
    end;

</div>

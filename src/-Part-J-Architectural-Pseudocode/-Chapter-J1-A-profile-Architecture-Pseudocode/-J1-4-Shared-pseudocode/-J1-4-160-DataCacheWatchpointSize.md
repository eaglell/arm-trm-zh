##### ​J1.4.160 DataCacheWatchpointSize

##### J1.4.160 DataCacheWatchpointSize

<div>

    // DataCacheWatchpointSize()
    // =========================
    // Return the IMPLEMENTATION DEFINED data cache watchpoint size
    func DataCacheWatchpointSize() => integer
    begin
        let size : integer = ImpDefInt(“Data Cache Invalidate Watchpoint Size”);
        assert IsPow2(size) && size >= 2^(UInt(CTR_EL0().DminLine) + 2) && size <= 2048;
        return size;
    end;

</div>

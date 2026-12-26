##### ​J1.4.232 ClearExclusiveByAddress

##### J1.4.232 ClearExclusiveByAddress

<div>

    // ClearExclusiveByAddress()
    // =========================
    // Clear the global Exclusives monitors for all PEs EXCEPT processorid if they
    // record any part of the physical address region of size bytes starting at paddress.
    // It is IMPLEMENTATION DEFINED whether the global Exclusives monitor for processorid
    // is also cleared if it records any part of the address region.
    impdef func ClearExclusiveByAddress(paddress : FullAddress,
                                        processorid : integer,
                                        size : integer)
    begin
        return;
    end;

</div>

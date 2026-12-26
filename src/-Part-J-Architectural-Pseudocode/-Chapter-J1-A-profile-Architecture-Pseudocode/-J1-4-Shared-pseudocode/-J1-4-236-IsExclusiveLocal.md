##### ​J1.4.236 IsExclusiveLocal

##### J1.4.236 IsExclusiveLocal

<div>

    // IsExclusiveLocal()
    // ==================
    // Return TRUE if the local Exclusives monitor for processorid includes all of
    // the physical address region of size bytes starting at paddress.
    impdef func IsExclusiveLocal(paddress : FullAddress, processorid : integer,
                                 size : integer) => boolean
    begin
        return FALSE;
    end;

</div>

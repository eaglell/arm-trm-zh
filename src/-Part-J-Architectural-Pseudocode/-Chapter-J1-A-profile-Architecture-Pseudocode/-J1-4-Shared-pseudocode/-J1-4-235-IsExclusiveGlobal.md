##### ​J1.4.235 IsExclusiveGlobal

##### J1.4.235 IsExclusiveGlobal

<div>

    // IsExclusiveGlobal()
    // ===================
    // Return TRUE if the global Exclusives monitor for processorid includes all of
    // the physical address region of size bytes starting at paddress.
    impdef func IsExclusiveGlobal(paddress : FullAddress,
                                  processorid : integer,
                                  size : integer) => boolean
    begin
        return TRUE;
    end;

</div>

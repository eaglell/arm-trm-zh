##### ​J1.4.256
IsExternalAbortTakenSynchronously

##### J1.4.256 IsExternalAbortTakenSynchronously

<div>

    // IsExternalAbortTakenSynchronously()
    // ===================================
    // Return an implementation specific value:
    // TRUE if the fault returned for the access can be taken synchronously,
    // FALSE otherwise.
    //
    // This might vary between accesses, for example depending on the error type
    // or memory type being accessed.
    // External aborts on data accesses and translation table walks on data accesses
    // can be either synchronous or asynchronous.
    //
    // When FEAT_DoubleFault is not implemented, External aborts on instruction
    // fetches and translation table walks on instruction fetches can be either
    // synchronous or asynchronous.
    // When FEAT_DoubleFault is implemented, all External abort exceptions on
    // instruction fetches and translation table walks on instruction fetches
    // must be synchronous.
    impdef func IsExternalAbortTakenSynchronously(memstatus : PhysMemRetStatus, iswrite : boolean,
                                                  desc : AddressDescriptor, size : integer,
                                                  accdesc : AccessDescriptor) => boolean
    begin
        return FALSE;
    end;

</div>

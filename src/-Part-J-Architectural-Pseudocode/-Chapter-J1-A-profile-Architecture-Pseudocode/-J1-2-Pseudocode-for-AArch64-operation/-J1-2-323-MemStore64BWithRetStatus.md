##### ​J1.2.323 MemStore64BWithRetStatus

##### J1.2.323 MemStore64BWithRetStatus

<div>

    // MemStore64BWithRetStatus()
    // ==========================
    // Generates the return status of memory write with ST64BV or ST64BV0
    // instructions. The status indicates if the operation succeeded, failed,
    // or was not supported at this memory location.
    impdef func MemStore64BWithRetStatus() => bits(64)
    begin
        return Zeros{64};
    end;

</div>

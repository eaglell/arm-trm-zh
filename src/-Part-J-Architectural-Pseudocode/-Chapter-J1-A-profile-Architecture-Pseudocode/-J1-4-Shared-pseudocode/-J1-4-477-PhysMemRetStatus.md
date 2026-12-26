##### ​J1.4.477 PhysMemRetStatus

##### J1.4.477 PhysMemRetStatus

<div>

    // PhysMemRetStatus
    // ================
    // Fields that relate only to return values of PhysMem functions.
    type PhysMemRetStatus of record {
        statuscode : Fault,       // Fault Status
        extflag : bit,            // IMPLEMENTATION DEFINED syndrome for External aborts
        merrorstate : ErrorState, // Optional error state returned on a physical memory access
        store64bstatus : bits(64) // Status of 64B store
    };

</div>

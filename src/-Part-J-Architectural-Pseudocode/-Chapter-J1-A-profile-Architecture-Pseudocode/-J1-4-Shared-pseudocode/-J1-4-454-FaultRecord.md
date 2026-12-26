##### ​J1.4.454 FaultRecord

##### J1.4.454 FaultRecord

<div>

    // FaultRecord
    // ===========
    // Fields that relate only to Faults.
    type FaultRecord of record {
        statuscode : Fault,             // Fault Status
        accessdesc : AccessDescriptor,  // Details of the faulting access
        vaddress   : bits(64),          // Faulting virtual address
        ipaddress : FullAddress,        // Intermediate physical address
        paddress : FullAddress,         // Physical address
        gpcf : GPCFRecord,              // Granule Protection Check Fault record
        gpcfs2walk : boolean,           // GPC for a stage 2 translation table walk
        s2fs1walk : boolean,            // Is on a stage 1 translation table walk
        write : boolean,                // TRUE for a write, FALSE for a read
        s1tagnotdata : boolean,         // TRUE for a fault due to tag not accessible at stage 1.
        tagaccess : boolean,            // TRUE for a fault due to NoTagAccess permission.
        level : integer,                // For translation, access flag and Permission faults
        extflag : bit,                  // IMPLEMENTATION DEFINED syndrome for External aborts
        secondstage : boolean,          // Is a stage 2 abort
        assuredonly : boolean,          // Stage 2 Permission fault due to AssuredOnly attribute
        toplevel    : boolean,          // Stage 2 Permission fault due to TopLevel
        overlay : boolean,              // Fault due to overlay permissions
        dirtybit : boolean,             // Fault due to dirty state
        domain : bits(4),               // Domain number, AArch32 only
        merrorstate : ErrorState,       // Incoming error state from memory
        hdbssf : boolean,               // Fault caused by HDBSS
        watchptinfo : WatchpointInfo,   // Watchpoint related fields
        debugmoe : bits(4)              // Debug method of entry, from AArch32 only
    };

</div>

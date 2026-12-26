##### ​J1.2.94 SPEOpType

##### J1.2.94 SPEOpType

<div>

    // SPEOpType
    // =========
    // Types of operation filtered by SPECollectRecord().
    type SPEOpType of enumeration {
        SPEOpType_Load,        // Any memory-read operation other than atomics, compare-and-swap,
                               // and swap
        SPEOpType_Store,       // Any memory-write operation, including atomics without return
        SPEOpType_LoadAtomic,  // Atomics with return, compare-and-swap and swap
        SPEOpType_Branch,      // Software write to the PC
        SPEOpType_OtherSVE,    // Other SVE operation
        SPEOpType_OtherSME,    // Other SME operation
        SPEOpType_Other,       // Any other class of operation
        SPEOpType_Invalid
    };

</div>

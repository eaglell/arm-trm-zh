##### ​J1.4.516 BranchType

##### J1.4.516 BranchType

<div>

    // BranchType
    // ==========
    // Information associated with a change in control flow.
    type BranchType of enumeration {
        BranchType_DIRCALL,     // Direct Branch with link
        BranchType_INDCALL,     // Indirect Branch with link
        BranchType_ERET,        // Exception return (indirect)
        BranchType_DBGEXIT,     // Exit from Debug state
        BranchType_RET,         // Indirect branch with function return hint
        BranchType_DIR,         // Direct branch
        BranchType_INDIR,       // Indirect branch
        BranchType_EXCEPTION,   // Exception entry
        BranchType_RESET,       // Reset
        BranchType_UNKNOWN};    // Other

</div>

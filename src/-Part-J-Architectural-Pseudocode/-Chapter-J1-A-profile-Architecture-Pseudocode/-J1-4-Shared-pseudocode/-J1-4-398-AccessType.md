##### ​J1.4.398 AccessType

##### J1.4.398 AccessType

<div>

    // AccessType
    // ==========
    type AccessType of enumeration {
        AccessType_IFETCH,     // Instruction FETCH
        AccessType_GPR,        // Software load/store to a General Purpose Register
        AccessType_FP,         // Software load/store to an FP register
        AccessType_ASIMD,      // Software ASIMD extension load/store instructions
        AccessType_SVE,        // Software SVE load/store instructions
        AccessType_SME,        // Software SME load/store instructions
        AccessType_IC,         // Sysop IC
        AccessType_DC,         // Sysop DC (not DC {Z,G,GZ}VA)
        AccessType_DCZero,     // Sysop DC {Z,G,GZ}VA
        AccessType_AT,         // Sysop AT
        AccessType_NV2,        // NV2 memory redirected access
        AccessType_SPE,        // Statistical Profiling buffer access
        AccessType_GCS,        // Guarded Control Stack access
        AccessType_TRBE,       // Trace Buffer access
        AccessType_GPTW,       // Granule Protection Table Walk
        AccessType_HACDBS,     // Access to the HACDBS structure
        AccessType_HDBSS,      // Access to entries in HDBSS
        AccessType_TTW         // Translation Table Walk
    };

</div>

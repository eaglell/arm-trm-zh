##### ​J1.2.247 GCSInstruction

##### J1.2.247 GCSInstruction

<div>

    // GCSInstruction
    // ==============
    type GCSInstruction of enumeration {
        GCSInstType_PRET,    // Procedure return without Pointer authentication
        GCSInstType_POPM,    // GCSPOPM instruction
        GCSInstType_PRETAA,  // Procedure return with Pointer authentication that used key A
        GCSInstType_PRETAB,  // Procedure return with Pointer authentication that used key B
        GCSInstType_SS1,     // GCSSS1 instruction
        GCSInstType_SS2,     // GCSSS2 instruction
        GCSInstType_POPCX,   // GCSPOPCX instruction
        GCSInstType_POPX     // GCSPOPX instruction
    };

</div>

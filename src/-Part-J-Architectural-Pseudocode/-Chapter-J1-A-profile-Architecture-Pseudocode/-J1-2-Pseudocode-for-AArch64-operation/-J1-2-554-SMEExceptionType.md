##### ​J1.2.554 SMEExceptionType

##### J1.2.554 SMEExceptionType

<div>

    // SMEExceptionType
    // ================
    type SMEExceptionType of enumeration {
        SMEExceptionType_AccessTrap,        // SME functionality trapped or disabled
        SMEExceptionType_Streaming,         // Illegal instruction in Streaming SVE mode
        SMEExceptionType_NotStreaming,      // Illegal instruction not in Streaming SVE mode
        SMEExceptionType_InactiveZA,        // Illegal instruction when ZA is inactive
        SMEExceptionType_InaccessibleZT0,   // Access to ZT0 is disabled
    };

</div>

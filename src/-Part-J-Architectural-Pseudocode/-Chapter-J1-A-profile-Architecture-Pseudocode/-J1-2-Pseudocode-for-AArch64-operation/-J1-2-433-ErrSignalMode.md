##### ​J1.2.433 ErrSignalMode

##### J1.2.433 ErrSignalMode

<div>

    // ErrSignalMode
    // =============
    // Implementation options for the ANERR/ADERR synchronous error behavior.
    type ErrSignalMode of enumeration {
        ErrSignalMode_NotImplemented,
        ErrSignalMode_EnSelfOnly,        // EnANERR-only / EnADERR-only
        ErrSignalMode_TiedToPeer,        // ANERR tied to ADERR, or vice versa
        ErrSignalMode_EnxNERRIndependent
    };

</div>

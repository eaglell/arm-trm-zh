##### ​J1.4.452 ErrorState

##### J1.4.452 ErrorState

<div>

    // ErrorState
    // ==========
    // The allowed error states that can be returned by memory and used by the PE.
    type ErrorState of enumeration {
                            ErrorState_UC,            // Uncontainable
                            ErrorState_UEU,           // Unrecoverable state
                            ErrorState_UEO,           // Restartable state
                            ErrorState_UER,           // Recoverable state
                            ErrorState_CE};           // Corrected

</div>

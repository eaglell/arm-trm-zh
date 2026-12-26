##### ​J1.4.172 ExceptionRecord

##### J1.4.172 ExceptionRecord

<div>

    // ExceptionRecord
    // ===============
    type ExceptionRecord of record {
        exceptype : Exception,           // Exception class
        syndrome : IssType,              // Syndrome record
        paddress : FullAddress,          // Physical fault address
        vaddress : bits(64),             // Virtual fault address
        ipavalid : boolean,              // Validity of Intermediate Physical fault address
        pavalid : boolean,               // Validity of Physical fault address
        NS : bit,                        // Intermediate Physical fault address space
        ipaddress : bits(NUM_PABITS),            // Intermediate Physical fault address
        trappedsyscallinst : boolean};   // Trapped SVC or SMC instruction

</div>

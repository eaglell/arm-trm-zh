##### ​J1.2.310 AddressSupportsLS64

##### J1.2.310 AddressSupportsLS64

<div>

    // AddressSupportsLS64()
    // =====================
    // Returns TRUE if the 64-byte block following the given address supports the
    // LD64B and ST64B instructions, and FALSE otherwise.
    impdef func AddressSupportsLS64(paddress : bits(NUM_PABITS)) => boolean
    begin
        return ImpDefBool(“Memory location supports ST64B and LD64B”);
    end;

</div>

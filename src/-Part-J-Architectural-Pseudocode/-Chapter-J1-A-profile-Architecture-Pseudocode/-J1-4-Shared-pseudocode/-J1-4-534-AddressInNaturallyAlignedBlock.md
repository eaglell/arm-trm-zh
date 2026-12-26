##### ​J1.4.534
AddressInNaturallyAlignedBlock

##### J1.4.534 AddressInNaturallyAlignedBlock

<div>

    // AddressInNaturallyAlignedBlock()
    // ================================
    // Returns TRUE if the given addresses are in the same naturally aligned block, and FALSE otherwise.
    // An address is in a naturally aligned block if it meets all applicable conditions below:
    // * is a power-of-two size.
    // * Is no larger than the DC ZVA block size if ESR_ELx.FnP is being set to 0b0, or EDHSR is not
    //   implemented or EDHSR.FnP is being set to 0b0 (as appropriate).
    // * Is no larger than the smallest implemented translation granule if ESR_ELx.FnP, or EDHSR.FnP
    //   (as appropriate) is being set to 0b1.
    // * Contains a watchpointed address accessed by the memory access or set of contiguous memory
    //   accesses that triggered the watchpoint.
    impdef func AddressInNaturallyAlignedBlock(address1 : bits(64), address2 : bits(64)) => boolean
    begin
        // Returns TRUE if address in within a naturally aligned block of memory as the watchpointed
        // location, else FALSE.
        return FALSE;
    end;

</div>

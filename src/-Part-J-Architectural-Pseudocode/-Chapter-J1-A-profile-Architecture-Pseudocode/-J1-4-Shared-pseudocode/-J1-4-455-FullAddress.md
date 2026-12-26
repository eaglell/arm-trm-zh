##### ​J1.4.455 FullAddress

##### J1.4.455 FullAddress

<div>

    // FullAddress
    // ===========
    // Physical or Intermediate Physical Address type.
    // Although AArch32 only has access to 40 bits of physical or intermediate physical address space,
    // the full address type has NUM_PABITS bits to allow interprocessing with AArch64.
    // The maximum physical or intermediate physical address size is IMPLEMENTATION DEFINED,
    // but never exceeds NUM_PABITS bits.
    type FullAddress of record {
        paspace : PASpace,
        address : bits(NUM_PABITS)
    };

</div>

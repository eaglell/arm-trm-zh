##### ​J1.2.614
ChooseRandomNonExcludedTag

##### J1.2.614 ChooseRandomNonExcludedTag

<div>

    // ChooseRandomNonExcludedTag()
    // ============================
    // The ChooseRandomNonExcludedTag function is used when GCR_EL1.RRND == ‘1’ to generate random
    // Allocation Tags.
    //
    // The resulting Allocation Tag is selected from the set [0,15], excluding any Allocation Tag where
    // exclude[tag_value] == 1. If ‘exclude’ is all Ones, the returned Allocation Tag is ‘0000’.
    //
    // This function is permitted to generate a non-deterministic selection from the set of non-excluded
    // Allocation Tags. A reasonable implementation should select a tag from a uniform distribution and
    // avoid common pitfalls such as modulo bias.
    //
    // This function can read RGSR_EL1 and/or write RGSR_EL1 to an IMPLEMENTATION DEFINED value.
    // If it is not capable of writing RGSR_EL1.SEED[15:0] to zero from a previous nonzero
    // RGSR_EL1.SEED value, it is IMPLEMENTATION DEFINED whether the randomness is significantly
    // impacted if RGSR_EL1.SEED[15:0] is set to zero.
    impdef func ChooseRandomNonExcludedTag(exclude_in : bits(16)) => bits(4)
    begin
        return ARBITRARY : bits(4);
    end;

</div>

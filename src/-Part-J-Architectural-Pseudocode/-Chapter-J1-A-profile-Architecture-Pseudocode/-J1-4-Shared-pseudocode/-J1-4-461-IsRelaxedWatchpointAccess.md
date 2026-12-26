##### ​J1.4.461 IsRelaxedWatchpointAccess

##### J1.4.461 IsRelaxedWatchpointAccess

<div>

    // IsRelaxedWatchpointAccess()
    // ===========================
    // Return TRUE if memory access is one of -
    // - SIMD&FP load/store instruction when the PE is in Streaming SVE mode
    // - SVE contiguous vector load/store instruction.
    // - SME load/store instruction
    func IsRelaxedWatchpointAccess(accdesc : AccessDescriptor) => boolean
    begin
        return (IsContiguousSVEAccess(accdesc) ||
                IsSMEAccess(accdesc) ||
                (IsSIMDFPAccess(accdesc) && InStreamingMode()));
    end;

</div>

##### ​J1.4.239 ProcessorID

##### J1.4.239 ProcessorID

<div>

    // ProcessorID()
    // =============
    // Return the ID of the currently executing PE.
    impdef func ProcessorID() => integer
    begin
        if HaveAArch64() then
            return UInt(MPIDR_EL1().Aff3 :: MPIDR_EL1().Aff2 :: MPIDR_EL1().Aff1 :: MPIDR_EL1().Aff0);
        else
            return UInt(MPIDR().Aff2 :: MPIDR().Aff1 :: MPIDR().Aff0);
        end;
    end;

</div>

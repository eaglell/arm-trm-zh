##### ​J1.2.347
MemCpyParametersIllformedE

##### J1.2.347 MemCpyParametersIllformedE

<div>

    // MemCpyParametersIllformedE()
    // ============================
    // Returns TRUE if the inputs are not well formed (in terms of their size and/or alignment)
    // for a CPYE* instruction for this implementation given the parameters of the destination,
    // source and size of the copy.
    impdef func MemCpyParametersIllformedE(memcpy : CPYParams) => boolean
    begin
        return FALSE;
    end;

</div>

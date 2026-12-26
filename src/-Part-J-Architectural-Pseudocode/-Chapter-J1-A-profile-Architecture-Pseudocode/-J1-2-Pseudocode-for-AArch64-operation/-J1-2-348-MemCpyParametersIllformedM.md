##### ​J1.2.348
MemCpyParametersIllformedM

##### J1.2.348 MemCpyParametersIllformedM

<div>

    // MemCpyParametersIllformedM()
    // ============================
    // Returns TRUE if the inputs are not well formed (in terms of their size and/or alignment)
    // for a CPYM* instruction for this implementation given the parameters of the destination,
    // source and size of the copy.
    impdef func MemCpyParametersIllformedM(memcpy : CPYParams) => boolean
    begin
        return FALSE;
    end;

</div>

##### ​J1.2.352
MemSetParametersIllformedE

##### J1.2.352 MemSetParametersIllformedE

<div>

    // MemSetParametersIllformedE()
    // ============================
    // Returns TRUE if the inputs are not well formed (in terms of their size and/or
    // alignment) for a SETE* or SETGE* instruction for this implementation given the
    // parameters of the destination and size of the set.
    impdef func MemSetParametersIllformedE(memset : SETParams) => boolean
    begin
        return FALSE;
    end;

</div>

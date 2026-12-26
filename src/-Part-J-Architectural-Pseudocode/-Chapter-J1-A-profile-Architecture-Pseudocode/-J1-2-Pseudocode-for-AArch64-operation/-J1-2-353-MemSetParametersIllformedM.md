##### ​J1.2.353
MemSetParametersIllformedM

##### J1.2.353 MemSetParametersIllformedM

<div>

    // MemSetParametersIllformedM()
    // ============================
    // Returns TRUE if the inputs are not well formed (in terms of their size and/or
    // alignment) for a SETM* or SETGM* instruction for this implementation given the
    // parameters of the destination and size of the copy.
    impdef func MemSetParametersIllformedM(memset : SETParams) => boolean
    begin
        return FALSE;
    end;

</div>

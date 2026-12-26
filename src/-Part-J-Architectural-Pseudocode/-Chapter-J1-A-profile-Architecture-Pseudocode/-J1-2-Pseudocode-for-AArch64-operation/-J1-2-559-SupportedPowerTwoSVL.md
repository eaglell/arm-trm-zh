##### ​J1.2.559 SupportedPowerTwoSVL

##### J1.2.559 SupportedPowerTwoSVL

<div>

    // SupportedPowerTwoSVL()
    // ======================
    // Return an IMPLEMENTATION DEFINED specific value
    // returns TRUE if SVL is supported and is a power of two, FALSE otherwise
    readonly impdef func SupportedPowerTwoSVL(nbits : integer) => boolean
    begin
        return IsPow2(nbits) && (nbits <= MAX_VL);
    end;

</div>

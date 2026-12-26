##### ​J1.4.389 ImpDefBits

##### J1.4.389 ImpDefBits

<div>

    // ImpDefBits()
    // ============
    // Return an IMPLEMENTATION DEFINED value of bits identified by the string parameter.
    readonly impdef func ImpDefBits{N}(x : string) => bits(N)
    begin
        return ARBITRARY : bits(N);
    end;

</div>

##### ​J1.4.391 ImpDefInt

##### J1.4.391 ImpDefInt

<div>

    // ImpDefInt()
    // ===========
    // Return an IMPLEMENTATION DEFINED integer value identified by the string parameter.
    readonly impdef func ImpDefInt(x : string) => integer
    begin
        return ARBITRARY : integer;
    end;
    type UnimplementedException of exception{-};

</div>

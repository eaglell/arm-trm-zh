##### ​J1.4.194 IsZeroBit

##### J1.4.194 IsZeroBit

<div>

    // IsZeroBit()
    // ===========
    pure func IsZeroBit{N}(x : bits(N)) => bit
    begin
        return if IsZero(x) then ‘1’ else ‘0’;
    end;

</div>

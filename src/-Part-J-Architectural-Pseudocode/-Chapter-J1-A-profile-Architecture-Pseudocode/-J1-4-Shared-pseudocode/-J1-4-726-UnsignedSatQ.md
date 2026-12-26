##### ​J1.4.726 UnsignedSatQ

##### J1.4.726 UnsignedSatQ

<div>

    // UnsignedSatQ()
    // ==============
    func UnsignedSatQ{N}(i : integer) => (bits(N), boolean)
    begin
        var result : integer;
        var saturated : boolean;
        if i > 2^N - 1 then
            result = 2^N - 1;
            saturated = TRUE;
        elsif i < 0 then
            result = 0;
            saturated = TRUE;
        else
            result = i;
            saturated = FALSE;
        end;
        return (result[N-1:0], saturated);
    end;

</div>

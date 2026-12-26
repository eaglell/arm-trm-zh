##### ​J1.4.722 SignedSatQ

##### J1.4.722 SignedSatQ

<div>

    // SignedSatQ()
    // ============
    func SignedSatQ{N}(i : integer) => (bits(N), boolean)
    begin
        var result : integer;
        var saturated : boolean;
        if i > 2^(N-1) - 1 then
            result = 2^(N-1) - 1;
            saturated = TRUE;
        elsif i < -(2^(N-1)) then
            result = -(2^(N-1));
            saturated = TRUE;
        else
            result = i;
            saturated = FALSE;
        end;
        return (result[N-1:0], saturated);
    end;

</div>

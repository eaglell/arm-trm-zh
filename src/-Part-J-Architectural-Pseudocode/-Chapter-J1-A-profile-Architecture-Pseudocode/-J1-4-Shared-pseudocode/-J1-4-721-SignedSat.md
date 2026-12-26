##### ​J1.4.721 SignedSat

##### J1.4.721 SignedSat

<div>

    // SignedSat()
    // ===========
    func SignedSat{N}(i : integer) => bits(N)
    begin
        let (result, -) : (bits(N), boolean) = SignedSatQ{N}(i);
        return result;
    end;

</div>

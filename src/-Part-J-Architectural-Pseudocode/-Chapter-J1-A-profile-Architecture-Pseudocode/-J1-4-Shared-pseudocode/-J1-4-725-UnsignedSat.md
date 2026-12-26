##### ​J1.4.725 UnsignedSat

##### J1.4.725 UnsignedSat

<div>

    // UnsignedSat()
    // =============
    func UnsignedSat{N}(i : integer) => bits(N)
    begin
        let (result, -) : (bits(N), boolean) = UnsignedSatQ{N}(i);
        return result;
    end;

</div>

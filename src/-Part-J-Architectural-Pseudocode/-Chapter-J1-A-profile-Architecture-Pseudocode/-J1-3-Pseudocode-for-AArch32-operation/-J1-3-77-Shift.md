##### ​J1.3.77 Shift

##### J1.3.77 Shift

<div>

    // Shift()
    // =======
    func Shift{N}(value : bits(N), srtype : SRType, amount : integer, carry_in : bit) => bits(N)
    begin
        let (result, -) : (bits(N), bit) = Shift_C{N}(value, srtype, amount, carry_in);
        return result;
    end;

</div>

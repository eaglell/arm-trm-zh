##### ​J1.4.720 ShiftSat

##### J1.4.720 ShiftSat

<div>

    // ShiftSat()
    // ==========
    func ShiftSat(shift : integer, esize : integer) => integer
    begin
        if shift > esize+1 then
            return esize+1;
        elsif shift < -(esize+1) then
            return -(esize+1);
        end;
        return shift;
    end;

</div>

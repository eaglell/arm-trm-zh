##### ​J1.2.525 FirstActive

##### J1.2.525 FirstActive

<div>

    // FirstActive()
    // =============
    func FirstActive{N}(mask : bits(N), x : bits(N), esize : integer) => bit
    begin
        let elements : integer = N DIV (esize DIV 8);
        for e = 0 to elements-1 do
            if ActivePredicateElement{N}(mask, e, esize) then
                return PredicateElement{N}(x, e, esize);
            end;
        end;
        return ‘0’;
    end;

</div>

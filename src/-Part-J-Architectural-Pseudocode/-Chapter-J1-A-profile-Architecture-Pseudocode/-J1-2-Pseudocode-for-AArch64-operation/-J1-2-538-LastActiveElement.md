##### ​J1.2.538 LastActiveElement

##### J1.2.538 LastActiveElement

<div>

    // LastActiveElement()
    // ===================
    func LastActiveElement{N}(mask : bits(N), esize : integer) => integer
    begin
        let elements : integer = N DIV (esize DIV 8);
        for e = elements-1 downto 0 do
            if ActivePredicateElement{N}(mask, e, esize) then return e; end;
        end;
        return -1;
    end;

</div>

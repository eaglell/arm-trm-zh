##### ​J1.2.537 LastActive

##### J1.2.537 LastActive

<div>

    // LastActive()
    // ============
    func LastActive{N}(mask : bits(N), x : bits(N), esize : integer) => bit
    begin
        let elements : integer = N DIV (esize DIV 8);
        for e = elements-1 downto 0 do
            if ActivePredicateElement{N}(mask, e, esize) then
                return PredicateElement{N}(x, e, esize);
            end;
        end;
        return ‘0’;
    end;

</div>

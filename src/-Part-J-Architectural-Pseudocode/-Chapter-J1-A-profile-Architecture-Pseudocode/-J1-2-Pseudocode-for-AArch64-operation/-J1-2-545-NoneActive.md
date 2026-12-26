##### ​J1.2.545 NoneActive

##### J1.2.545 NoneActive

<div>

    // NoneActive()
    // ============
    func NoneActive{N}(mask : bits(N), x : bits(N), esize : integer) => bit
    begin
        let elements : integer = N DIV (esize DIV 8);
        for e = 0 to elements-1 do
            if ActivePredicateElement{N}(mask, e, esize) && ActivePredicateElement{N}(x, e, esize) then
                return ‘0’;
            end;
        end;
        return ‘1’;
    end;

</div>

##### ​J1.2.491 AllElementsActive

##### J1.2.491 AllElementsActive

<div>

    // AllElementsActive()
    // ===================
    // Return TRUE if all the elements are active in the mask. Otherwise,
    // return FALSE.
    func AllElementsActive{N}(mask : bits(N), esize : integer) => boolean
    begin
        let elements : integer = N DIV (esize DIV 8);
        var active : integer = 0;
        for e = 0 to elements-1 do
            if ActivePredicateElement{N}(mask, e, esize) then active = active + 1; end;
        end;
        return active == elements;
    end;

</div>

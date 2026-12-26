##### ​J1.2.492 AnyActiveElement

##### J1.2.492 AnyActiveElement

<div>

    // AnyActiveElement()
    // ==================
    // Return TRUE if there is at least one active element in mask. Otherwise,
    // return FALSE.
    func AnyActiveElement{N}(mask : bits(N), esize : integer) => boolean
    begin
        return LastActiveElement{N}(mask, esize) >= 0;
    end;

</div>

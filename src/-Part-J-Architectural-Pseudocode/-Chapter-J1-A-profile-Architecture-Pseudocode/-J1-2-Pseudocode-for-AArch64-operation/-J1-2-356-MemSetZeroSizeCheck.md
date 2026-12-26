##### ​J1.2.356 MemSetZeroSizeCheck

##### J1.2.356 MemSetZeroSizeCheck

<div>

    // MemSetZeroSizeCheck()
    // =====================
    // Returns TRUE if the implementation option is checked on a set of size zero remaining.
    func MemSetZeroSizeCheck() => boolean
    begin
        return ImpDefBool(“Implementation option is checked with a setsize of 0”);
    end;

</div>

##### ​J1.2.350 MemCpyZeroSizeCheck

##### J1.2.350 MemCpyZeroSizeCheck

<div>

    // MemCpyZeroSizeCheck()
    // =====================
    // Returns TRUE if the implementation option is checked on a copy of size zero remaining.
    func MemCpyZeroSizeCheck() => boolean
    begin
        return ImpDefBool(“Implementation option is checked with a cpysize of 0”);
    end;

</div>

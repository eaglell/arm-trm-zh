##### ​J1.2.357 MemStageCpyZeroSizeCheck

##### J1.2.357 MemStageCpyZeroSizeCheck

<div>

    // MemStageCpyZeroSizeCheck()
    // ==========================
    // Returns TRUE if the implementation option is checked on a stage copy of size zero remaining.
    func MemStageCpyZeroSizeCheck() => boolean
    begin
        return ImpDefBool(“Implementation option is checked with a stage cpysize of 0”);
    end;

</div>

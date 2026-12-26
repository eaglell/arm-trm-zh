##### ​J1.2.358 MemStageSetZeroSizeCheck

##### J1.2.358 MemStageSetZeroSizeCheck

<div>

    // MemStageSetZeroSizeCheck()
    // ==========================
    // Returns TRUE if the implementation option is checked on a stage set of size zero remaining.
    func MemStageSetZeroSizeCheck() => boolean
    begin
        return ImpDefBool(“Implementation option is checked with a stage setsize of 0”);
    end;

</div>

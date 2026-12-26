##### ​J1.2.416
PtrHasUpperAndLowerAddRanges

##### J1.2.416 PtrHasUpperAndLowerAddRanges

<div>

    // PtrHasUpperAndLowerAddRanges()
    // ==============================
    // Returns TRUE if the pointer has upper and lower address ranges, FALSE otherwise.
    func PtrHasUpperAndLowerAddRanges() => boolean
    begin
        let regime : Regime = TranslationRegime(PSTATE.EL);
        return HasUnprivileged(regime);
    end;

</div>

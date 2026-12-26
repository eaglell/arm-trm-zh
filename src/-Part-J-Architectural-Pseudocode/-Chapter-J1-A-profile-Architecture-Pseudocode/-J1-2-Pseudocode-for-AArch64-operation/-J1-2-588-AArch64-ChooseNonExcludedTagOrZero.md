##### ​J1.2.588
AArch64_ChooseNonExcludedTagOrZero

##### J1.2.588 AArch64_ChooseNonExcludedTagOrZero

<div>

    // AArch64_ChooseNonExcludedTagOrZero()
    // ====================================
    // Return a tag derived from the start and the offset values, excluding any
    // tags in the given mask, or zero if Allocation Tag access is not enabled.
    func AArch64_ChooseNonExcludedTagOrZero(tag : bits(4), offset : bits(4),
                                            exclude : bits(16)) => bits(4)
    begin
        if IsMTEEnabled(PSTATE.EL) then
            return AArch64_ChooseNonExcludedTag(tag, offset, exclude);
        else
            return ‘0000’;
        end;
    end;

</div>

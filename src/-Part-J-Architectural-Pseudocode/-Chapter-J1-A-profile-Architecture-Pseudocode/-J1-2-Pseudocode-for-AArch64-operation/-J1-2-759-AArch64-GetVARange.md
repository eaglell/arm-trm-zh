##### ​J1.2.759 AArch64_GetVARange

##### J1.2.759 AArch64_GetVARange

<div>

    // AArch64_GetVARange()
    // ====================
    // Determines if the VA that is to be translated lies in LOWER or UPPER address range.
    readonly func AArch64_GetVARange(va : bits(64)) => VARange
    begin
        if va[55] == ‘0’ then
            return VARange_LOWER;
        else
            return VARange_UPPER;
        end;
    end;

</div>
